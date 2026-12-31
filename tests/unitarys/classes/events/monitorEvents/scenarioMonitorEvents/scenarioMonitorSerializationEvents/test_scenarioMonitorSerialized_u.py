"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorSerializationEvents.scenarioMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorSerialized
    target = ScenarioMonitorTarget()
    mothers = (MonitorSerialized, ScenarioMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioMonitorSerializationEvent",
        "event": "scenario monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor serialized event"
    }
