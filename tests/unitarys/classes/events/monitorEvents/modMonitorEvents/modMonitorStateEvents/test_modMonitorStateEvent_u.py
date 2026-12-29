"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorStateEvent
    target = ModMonitorTarget()
    mothers = (MonitorStateEvent, ModMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "modMonitorStateEvent",
        "event": "mod monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor state event",
        "classDescription": "class contained all basic information/functinality of a mod monitor state event"
    }
