"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorDisabled
    target = EventMonitorTarget()
    mothers = (MonitorDisabled, EventMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventMonitorStateEvent",
        "event": "event monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor disabled event",
        "classDescription": "class contained all basic information/functinality of an event monitor disabled event"
    }
