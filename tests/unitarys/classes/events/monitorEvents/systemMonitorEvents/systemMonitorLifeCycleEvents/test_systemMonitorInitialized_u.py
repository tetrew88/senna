"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorInitialized
    target = SystemMonitorTarget()
    mothers = (MonitorInitialized, SystemMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleEvent",
        "event": "system monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a system monitor initialized event"
    }
