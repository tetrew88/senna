"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorAccessEvents.modMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorAccessEvent
    target = ModMonitorTarget()
    mothers = (MonitorAccessEvent, ModMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "modMonitorAccessEvent",
        "event": "mod monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor access event",
        "classDescription": "class contained all basic information/functinality of a mod monitor access event"
    }
