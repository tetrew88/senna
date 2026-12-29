"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorInactiveError
    target = EventMonitorTarget()
    mothers = (MonitorInactiveError, EventMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventMonitorStateError",
        "event": "event monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of event monitor inactive error",
        "classDescription": "class contained all basic information/functinality of an event monitor inactive error"
    }
