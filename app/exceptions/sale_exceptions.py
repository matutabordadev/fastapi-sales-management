class SaleError(Exception):
    pass


class InvalidSaleDataError(SaleError):
    pass


class SaleNotFoundError(SaleError):
    pass