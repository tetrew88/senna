"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorLifeCycleEvent
    target = MonitorTarget()
    mothers = (ClassLifeCycleEvent, MonitorEvent)
    defaultValues = {
        "eventType": "monitorLifeCycleEvent",
        "event": "monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a monitor life cycle event"
    }
