"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorEvent
    target = ScenarioMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "scenarioMonitorEvent",
        "event": "scenario monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor event",
        "classDescription": "class contained all basic information/functinality of all scenario monitor event of the core"
    }
