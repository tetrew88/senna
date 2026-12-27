"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorAccessEvents.monitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorInspected
    target = MonitorTarget()
    mothers = (MonitorAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "monitorAccessEvent",
        "event": "monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a monitor inspected event"
    }
