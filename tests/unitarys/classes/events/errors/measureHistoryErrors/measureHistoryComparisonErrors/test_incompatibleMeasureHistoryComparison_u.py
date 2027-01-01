"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryComparisonErrors.incompatibleMeasureHistoryComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleMeasureHistoryComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleMeasureHistoryComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleMeasureHistoryComparison
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureHistoryComparisonError",
        "event": "incompatible measure history comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible measure history comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible measure history comparison error"
    }
