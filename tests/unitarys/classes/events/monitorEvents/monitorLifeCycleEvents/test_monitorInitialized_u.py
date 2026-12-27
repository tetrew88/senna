"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorInitialized
    target = MonitorTarget()
    mothers = (MonitorLifeCycleEvent,)
    defaultValues = {
        "eventType": "monitorLifeCycleEvent",
        "event": "monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a monitor initialized event"
    }
