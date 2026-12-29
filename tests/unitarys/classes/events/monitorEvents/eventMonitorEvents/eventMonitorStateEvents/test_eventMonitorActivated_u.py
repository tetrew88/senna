"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorActivated
    target = EventMonitorTarget()
    mothers = (MonitorActivated, EventMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventMonitorStateEvent",
        "event": "event monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor activated event",
        "classDescription": "class contained all basic information/functinality of an event monitor activated event"
    }
