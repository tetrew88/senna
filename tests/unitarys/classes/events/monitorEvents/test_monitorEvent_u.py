"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorEvent
    target = MonitorTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "monitorEvent",
        "event": "monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor event",
        "classDescription": "class contained all basic information/functinality of all monitor event of the core"
    }
