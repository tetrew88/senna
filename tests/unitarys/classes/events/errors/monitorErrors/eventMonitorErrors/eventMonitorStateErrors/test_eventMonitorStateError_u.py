"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorStateError
    target = EventMonitorTarget()
    mothers = (MonitorStateError, EventMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "eventMonitorStateError",
        "event": "event monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor state error",
        "classDescription": "class contained all basic information/functinality of an event monitor state error"
    }
