"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.eventMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_eventMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = EventMonitorComparisonError
    target = EventMonitorTarget()
    mothers = (MonitorComparisonError, EventMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventMonitorComparisonError",
        "event": "event monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an event monitor comparison error"
    }
