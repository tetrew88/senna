"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorStarted
    target = SystemMonitorTarget()
    mothers = (MonitorStarted, SystemMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "systemMonitorOperationEvent",
        "event": "system monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor started event",
        "classDescription": "class contained all basic information/functinality of a system monitor started event"
    }
