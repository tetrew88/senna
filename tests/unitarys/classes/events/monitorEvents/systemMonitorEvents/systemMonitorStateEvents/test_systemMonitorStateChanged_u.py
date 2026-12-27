"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorStateChanged
    target = SystemMonitorTarget()
    mothers = (MonitorStateChanged, SystemMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemMonitorStateEvent",
        "event": "system monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a system monitor state changed event"
    }
