"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorUnlocked
    target = EventMonitorTarget()
    mothers = (MonitorUnlocked, EventMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventMonitorStateEvent",
        "event": "event monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of an event monitor unlocked event"
    }
