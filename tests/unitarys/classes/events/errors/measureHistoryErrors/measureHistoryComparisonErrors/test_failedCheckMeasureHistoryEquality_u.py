"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryComparisonErrors.failedCheckMeasureHistoryEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckMeasureHistoryEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMeasureHistoryEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckMeasureHistoryEquality
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureHistoryComparisonError",
        "event": "failed check measure history equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check measure history equality error",
        "classDescription": "class contained all basic information/functinality of a failed check measure history equality error"
    }
