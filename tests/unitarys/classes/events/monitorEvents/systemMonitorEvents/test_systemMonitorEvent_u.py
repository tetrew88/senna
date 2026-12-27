"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorEvent
    target = SystemMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "systemMonitorEvent",
        "event": "system monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor event",
        "classDescription": "class contained all basic information/functinality of all system monitor event of the core"
    }
