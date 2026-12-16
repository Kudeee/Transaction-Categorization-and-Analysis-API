from fastapi import APIRouter, HTTPException, status

from ..models.categorization_rule import Categorization_Rule as RuleModel
from ..schemas.rule import Rule as RuleSchema

router = APIRouter(prefix="/rule")

# @router.get('/', response_model=RuleSchema)
