"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorExpired
    target = MonitorTarget()
    mothers = (MonitorLifeCycleEvent,)
    defaultValues = {
        "eventType": "monitorLifeCycleEvent",
        "event": "monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor expired event",
        "classDescription": "class contained all basic information/functinality of a monitor expired event"
    }
