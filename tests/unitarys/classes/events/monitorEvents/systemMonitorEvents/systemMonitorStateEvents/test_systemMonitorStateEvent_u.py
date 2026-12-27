"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorStateEvent
    target = SystemMonitorTarget()
    mothers = (MonitorStateEvent, SystemMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemMonitorStateEvent",
        "event": "system monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor state event",
        "classDescription": "class contained all basic information/functinality of a system monitor state event"
    }
