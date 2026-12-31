"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioSerializationErrors.scenarioSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioSerializationError
    target = ScenarioTarget()
    mothers = (ClassSerializationError, ScenarioError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioSerializationError",
        "event": "scenario serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario serialization error",
        "classDescription": "class contained all basic information/functinality of all scenario serialization error of the core"
    }
