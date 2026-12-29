"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorConformityChecked
    target = EventMonitorTarget()
    mothers = (MonitorConformityChecked, EventMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventMonitorStateEvent",
        "event": "event monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of an event monitor conformity checked event"
    }
