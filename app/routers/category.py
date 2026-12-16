from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ..database import SessionDep
from ..models.category import Category as CategoryModel
from ..schemas import category as CategorySchema
from ..utils.oauth2 import get_current_user

router = APIRouter(prefix="/categories")


@router.get("", response_model=list[CategorySchema.Category])
def get_categories(
    db: SessionDep, current_user: Annotated[int, Depends(get_current_user)]
):
    categories = db.query(CategoryModel).filter(
        CategoryModel.user_id == current_user.id  # pyright: ignore[reportAttributeAccessIssue]
    )

    return categories


@router.post("/category", response_model=CategorySchema.Category)
def create_category(
    category: CategorySchema.CategoryCreate,
    db: SessionDep,
    current_user: Annotated[int, Depends(get_current_user)],
):

    new_category = CategoryModel(user_id=current_user.id, name=category.name)  # pyright: ignore[reportAttributeAccessIssue]

    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return new_category


@router.put("/category/{id}", response_model=CategorySchema.Category)
def update_category(
    id: int,
    updated_category: CategorySchema.CategoryUpdate,
    db: SessionDep,
    current_user: Annotated[int, Depends(get_current_user)],
):
    to_update_query = db.query(CategoryModel).filter(CategoryModel.id == id)
    category = to_update_query.first()

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"category with id: {id} was not found.",  # pyright: ignore[reportAttributeAccessIssue]
        )

    if category.user_id != current_user.id:  # pyright: ignore[reportAttributeAccessIssue]
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authorized to perform requested action.",
        )

    to_update_query.update(updated_category.model_dump(), synchronize_session=False)  # pyright: ignore[reportAttributeAccessIssue, reportArgumentType]

    db.commit()

    return to_update_query.first()


@router.delete("/category/{id}")
def delete_category(
    id: int, db: SessionDep, current_user: Annotated[int, Depends(get_current_user)]
):
    to_delete = db.query(CategoryModel).filter(CategoryModel.id == id)
    category = to_delete.first()

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"category with id: {id} was not found.",  # pyright: ignore[reportAttributeAccessIssue]
        )

    if category.user_id != current_user.id:  # pyright: ignore[reportAttributeAccessIssue]
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authorized to perform requested action.",
        )

    to_delete.delete(synchronize_session=False)

    db.commit()

    return HTTPException(
        status_code=status.HTTP_204_NO_CONTENT, detail="category was deleted."
    )
