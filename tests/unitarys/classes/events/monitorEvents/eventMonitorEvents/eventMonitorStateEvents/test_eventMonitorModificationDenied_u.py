"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorModificationDenied
    target = EventMonitorTarget()
    mothers = (MonitorModificationDenied, EventMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "eventMonitorStateEvent",
        "event": "event monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of event monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of an event monitor modification denied event"
    }
