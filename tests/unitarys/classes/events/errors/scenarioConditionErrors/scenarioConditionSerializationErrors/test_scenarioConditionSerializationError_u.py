"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionSerializationErrors.scenarioConditionSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionSerializationError
    target = ScenarioConditionTarget()
    mothers = (ClassSerializationError, ScenarioConditionError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioConditionSerializationError",
        "event": "scenario condition serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario condition serialization error",
        "classDescription": "class contained all basic information/functinality of all scenario condition serialization error of the core"
    }
