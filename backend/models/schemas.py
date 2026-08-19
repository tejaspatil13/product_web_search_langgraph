from typing import Optional

from pydantic import BaseModel


class Product(BaseModel):

    ProductID: Optional[str] = None
    ProductName: Optional[str] = None
    SKU: Optional[str] = None
    ShortDescription: Optional[str] = None
    CategoryName: Optional[str] = None
    SubCategoryName: Optional[str] = None
    ManufacturerName: Optional[str] = None
    ProductImage: Optional[str] = None