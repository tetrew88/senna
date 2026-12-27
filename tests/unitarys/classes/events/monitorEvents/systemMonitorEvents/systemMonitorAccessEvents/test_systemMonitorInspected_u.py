"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorAccessEvents.systemMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorInspected
    target = SystemMonitorTarget()
    mothers = (MonitorInspected, SystemMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "systemMonitorAccessEvent",
        "event": "system monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a system monitor inspected event"
    }
