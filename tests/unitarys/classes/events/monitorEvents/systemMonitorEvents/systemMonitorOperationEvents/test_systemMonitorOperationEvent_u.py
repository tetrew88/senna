"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorOperationEvent
    target = SystemMonitorTarget()
    mothers = (MonitorOperationEvent, SystemMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "systemMonitorOperationEvent",
        "event": "system monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor operation event",
        "classDescription": "class contained all basic information/functinality of a system monitor operation event"
    }
