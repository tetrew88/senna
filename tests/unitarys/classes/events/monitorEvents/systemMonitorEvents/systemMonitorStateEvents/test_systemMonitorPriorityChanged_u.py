"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorPriorityChanged
    target = SystemMonitorTarget()
    mothers = (MonitorPriorityChanged, SystemMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "systemMonitorStateEvent",
        "event": "system monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a system monitor priority changed event"
    }
