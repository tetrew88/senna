"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorAccessEvents.modMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorInspected
    target = ModMonitorTarget()
    mothers = (MonitorInspected, ModMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "modMonitorAccessEvent",
        "event": "mod monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a mod monitor inspected event"
    }
