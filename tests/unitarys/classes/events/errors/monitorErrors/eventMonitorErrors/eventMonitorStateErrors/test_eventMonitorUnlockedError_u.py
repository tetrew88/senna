"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorUnlockedError
    target = EventMonitorTarget()
    mothers = (MonitorUnlockedError, EventMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventMonitorStateError",
        "event": "event monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of event monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of an event monitor unlocked error"
    }
