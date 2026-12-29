"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorLockedError
    target = EventMonitorTarget()
    mothers = (MonitorLockedError, EventMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventMonitorStateError",
        "event": "event monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of event monitor locked error",
        "classDescription": "class contained all basic information/functinality of an event monitor locked error"
    }
