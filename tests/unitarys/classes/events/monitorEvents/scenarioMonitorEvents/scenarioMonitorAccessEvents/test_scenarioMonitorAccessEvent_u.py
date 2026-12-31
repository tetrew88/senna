"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorAccessEvents.scenarioMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorAccessEvent
    target = ScenarioMonitorTarget()
    mothers = (MonitorAccessEvent, ScenarioMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioMonitorAccessEvent",
        "event": "scenario monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor access event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor access event"
    }
