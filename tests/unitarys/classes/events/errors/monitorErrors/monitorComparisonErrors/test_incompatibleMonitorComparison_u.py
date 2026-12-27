"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorComparisonErrors.incompatibleMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleMonitorComparison
    target = MonitorTarget()
    mothers = (MonitorComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "monitorComparisonError",
        "event": "incompatible monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible monitor comparison error"
    }
