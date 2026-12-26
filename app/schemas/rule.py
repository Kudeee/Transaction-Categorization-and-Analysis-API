from pydantic import BaseModel


class Rule(BaseModel):
    keyword: str
    category_id: int
    match_type: str
    priority: int
    is_active: bool


class RuleCreate(Rule):
    pass


class RuleUpdate(BaseModel):
    keyword: str
    match_type: str
    priority: int
