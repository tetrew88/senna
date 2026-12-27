"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorStopped
    target = SystemMonitorTarget()
    mothers = (MonitorStopped, SystemMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "systemMonitorOperationEvent",
        "event": "system monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a system monitor stopped event"
    }
