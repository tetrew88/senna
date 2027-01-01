"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.incompatibleMeasureMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleMeasureMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleMeasureMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleMeasureMonitorComparison
    target = MeasureMonitorTarget()
    mothers = (IncompatibleMonitorComparison, MeasureMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureMonitorComparisonError",
        "event": "incompatible measure monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible measure monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible measure monitor comparison error"
    }