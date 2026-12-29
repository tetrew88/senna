"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.incompatibleEventMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleEventMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleEventMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleEventMonitorComparison
    target = EventMonitorTarget()
    mothers = (IncompatibleMonitorComparison, EventMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventMonitorComparisonError",
        "event": "incompatible event monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible event monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible event monitor comparison error"
    }
