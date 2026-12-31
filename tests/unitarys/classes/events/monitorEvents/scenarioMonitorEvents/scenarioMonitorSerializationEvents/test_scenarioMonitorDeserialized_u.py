"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorSerializationEvents.scenarioMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorDeserialized
    target = ScenarioMonitorTarget()
    mothers = (MonitorDeserialized, ScenarioMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioMonitorSerializationEvent",
        "event": "scenario monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor deserialized event"
    }
