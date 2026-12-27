"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.systemStockageComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_systemStockageComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SystemStockageComparisonError
    target = SystemStockageTarget()
    mothers = (SystemComponentComparisonError, FolderComparisonError, SystemStockageError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemStockageComparisonError",
        "event": "system stockage comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system stockage comparison error",
        "classDescription": "class contained all basic information/functinality of a system stockage comparison error"
    }
