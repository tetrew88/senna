"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorSerializationErrors.scenarioMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorSerializationError
    target = ScenarioMonitorTarget()
    mothers = (MonitorSerializationError, ScenarioMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioMonitorSerializationError",
        "event": "scenario monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor serialization error"
    }
