from pydantic import BaseModel, Field
from typing import List


class Cash(BaseModel):
    inventoryDiscountWithTax: int
    inventoryPriceWithoutDiscounts: int | None

class CashDetails(BaseModel):
    cash: Cash

class Car(BaseModel):
    ADL_OPTS: List[str] | None
    AUTOPILOT: List[str]
    ActualRange: int | None = None
    ActualRangeUnit: str # mi
    CABIN_CONFIG: List[str] # ['FIVE'],
    HasDamagePhotos: bool
    INTERIOR: List[str]
    InspectionDocumentGuid: str | None
    InventoryPrice: int
    FactoryCode: str
    FactoryGatedDate: str   #'2020-08-22T09:37:04.000000',
    DamageDisclosureStatus: str | None
    DestinationHandlingFee: int
    Discount: int
    CashDetails: CashDetails
    City: str
    MetroName: str
    Model: str
    Odometer: int
    OdometerType: str # Miles
    Price: int
    PriceAdjustmentUsed: int
    PurchasePrice: int
    SalesMetro: str | None
    StateProvince: str
    StateProvinceLongName: str
    TRIM: List[str]
    TitleStatus: str
    TotalPrice: int
    TrimCode: str
    TrimName: str # 'Long Range All-Wheel Drive Performance',
    TrimVariantCode: str #'PERF',
    VIN: str #'5YJYGDEF3LF039593',
    VehicleHistory: str #'CLEAN',
    Year: int #2020,

class TeslaInventoryResults(BaseModel):
    results: List[Car]
    total_matches_found: int
