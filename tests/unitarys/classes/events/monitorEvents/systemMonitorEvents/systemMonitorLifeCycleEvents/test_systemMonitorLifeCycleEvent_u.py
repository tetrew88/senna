"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorLifeCycleEvent
    target = SystemMonitorTarget()
    mothers = (MonitorLifeCycleEvent, SystemMonitorEvent)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleEvent",
        "event": "system monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a system monitor life cycle event"
    }
