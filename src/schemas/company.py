from typing import List, Optional, Any
from pydantic import BaseModel

class TextContent(BaseModel):
    content: str
    link: Optional[Any]

class RichTextItem(BaseModel):
    type: str
    text: TextContent
    annotations: dict
    plain_text: str
    href: Optional[Any]

class PropertyField(BaseModel):
    # id: str
    # type: str
    rich_text: Optional[List[RichTextItem]] = None
    title: Optional[List[RichTextItem]] = None

class Properties(BaseModel):
    tech_stack: PropertyField
    role: PropertyField
    responsibility: PropertyField
    company_name: PropertyField

# class Parent(BaseModel):
#     type: str
#     database_id: str

class Page(BaseModel):
    # object: str
    # id: str
    # created_time: str
    # last_edited_time: str
    # created_by: dict
    # last_edited_by: dict
    cover: Optional[Any]
    icon: Optional[Any]
    # parent: Parent
    # archived: bool
    # in_trash: bool
    properties: Properties
    # url: str
    # public_url: Optional[Any]

class NotionResponse(BaseModel):
    # object: str
    results: List[Page]
    next_cursor: Optional[Any]
    has_more: bool
    # type: str
    # page_or_database: dict
    # request_id: str