"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorExpired
    target = SystemMonitorTarget()
    mothers = (MonitorExpired, SystemMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleEvent",
        "event": "system monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor expired event",
        "classDescription": "class contained all basic information/functinality of a system monitor expired event"
    }
