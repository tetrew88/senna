"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryComparisonErrors.measureHistoryComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_measureHistoryComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = MeasureHistoryComparisonError
    target = MeasureHistoryTarget()
    mothers = (ClassComparisonError, MeasureHistoryError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureHistoryComparisonError",
        "event": "measure history comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure history comparison error",
        "classDescription": "class contained all basic information/functinality of all measure history comparison error of the core"
    }
