"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorAccessEvents.systemMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorAccessEvent
    target = SystemMonitorTarget()
    mothers = (MonitorAccessEvent, SystemMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemMonitorAccessEvent",
        "event": "system monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor access event",
        "classDescription": "class contained all basic information/functinality of a system monitor access event"
    }
