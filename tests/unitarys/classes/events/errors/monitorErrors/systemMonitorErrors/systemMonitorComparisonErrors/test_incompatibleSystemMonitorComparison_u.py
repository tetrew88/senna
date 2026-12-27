"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorComparisonErrors.incompatibleSystemMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleSystemMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleSystemMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleSystemMonitorComparison
    target = SystemMonitorTarget()
    mothers = (IncompatibleMonitorComparison, SystemMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemMonitorComparisonError",
        "event": "incompatible system monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible system monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible system monitor comparison error"
    }
