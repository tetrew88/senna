"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.incompatibleModMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleModMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleModMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleModMonitorComparison
    target = ModMonitorTarget()
    mothers = (IncompatibleMonitorComparison, ModMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modMonitorComparisonError",
        "event": "incompatible mod monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible mod monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible mod monitor comparison error"
    }
