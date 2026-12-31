"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorSerializationEvents.scenarioMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorSerializationEvent
    target = ScenarioMonitorTarget()
    mothers = (MonitorSerializationEvent, ScenarioMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioMonitorSerializationEvent",
        "event": "scenario monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor serialization event"
    }
