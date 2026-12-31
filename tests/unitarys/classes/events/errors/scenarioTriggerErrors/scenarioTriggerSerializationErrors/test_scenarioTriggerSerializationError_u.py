"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerSerializationErrors.scenarioTriggerSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerSerializationError
    target = ScenarioTriggerTarget()
    mothers = (ClassSerializationError, ScenarioTriggerError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioTriggerSerializationError",
        "event": "scenario trigger serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario trigger serialization error",
        "classDescription": "class contained all basic information/functinality of all scenario trigger serialization error of the core"
    }
