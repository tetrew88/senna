"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.ramComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_ramComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the RamComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = RamComparisonError
    target = RamTarget()
    mothers = (SystemStockageComparisonError, RamError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "ramComparisonError",
        "event": "ram comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of ram comparison error",
        "classDescription": "class contained all basic information/functinality of a ram comparison error"
    }
