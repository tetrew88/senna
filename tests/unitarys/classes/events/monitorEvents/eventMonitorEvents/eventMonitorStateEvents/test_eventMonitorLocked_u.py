"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorLocked
    target = EventMonitorTarget()
    mothers = (MonitorLocked, EventMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventMonitorStateEvent",
        "event": "event monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor locked event",
        "classDescription": "class contained all basic information/functinality of an event monitor locked event"
    }
