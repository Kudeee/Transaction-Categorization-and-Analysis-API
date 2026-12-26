from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ..database import SessionDep
from ..models.categorization_rule import Categorization_Rule as RuleModel
from ..schemas import rule as RuleSchema
from ..utils.oauth2 import get_current_user

router = APIRouter(prefix="/rules")


@router.get("", response_model=list[RuleSchema.Rule])
def getRules(db: SessionDep, current_user: Annotated[int, Depends(get_current_user)]):
    rules = db.query(RuleModel).filter(RuleModel.user_id == current_user.id).all()  # pyright: ignore[reportAttributeAccessIssue]

    return rules


@router.post("/rule", response_model=RuleSchema.RuleCreate)
def create_category(
    rule: RuleSchema.Rule,
    db: SessionDep,
    current_user: Annotated[int, Depends(get_current_user)],
):

    new_rule = RuleModel(user_id=current_user.id, **rule.model_dump())  # pyright: ignore[reportAttributeAccessIssue]

    db.add(new_rule)
    db.commit()
    db.refresh(new_rule)

    return new_rule


@router.put("/rule/{id}", response_model=RuleSchema.Rule)
def update_category(
    id: int,
    updated_rule: RuleSchema.RuleUpdate,
    db: SessionDep,
    current_user: Annotated[int, Depends(get_current_user)],
):
    to_update_query = db.query(RuleModel).filter(RuleModel.id == id)
    rule = to_update_query.first()

    if rule is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"rule with id: {id} was not found.",  # pyright: ignore[reportAttributeAccessIssue]
        )

    if rule.user_id != current_user.id:  # pyright: ignore[reportAttributeAccessIssue]
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authorized to perform requested action.",
        )

    to_update_query.update(updated_rule.model_dump(), synchronize_session=False)  # pyright: ignore[reportAttributeAccessIssue, reportArgumentType]

    db.commit()

    return to_update_query.first()


@router.delete("/rule/{id}")
def delete_category(
    id: int, db: SessionDep, current_user: Annotated[int, Depends(get_current_user)]
):
    to_delete = db.query(RuleModel).filter(RuleModel.id == id)
    rule = to_delete.first()

    if rule is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Rule with id: {id} was not found.",  # pyright: ignore[reportAttributeAccessIssue]
        )

    if rule.user_id != current_user.id:  # pyright: ignore[reportAttributeAccessIssue]
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authorized to perform requested action.",
        )

    to_delete.delete(synchronize_session=False)

    db.commit()

    return HTTPException(
        status_code=status.HTTP_204_NO_CONTENT, detail="rule was deleted."
    )
