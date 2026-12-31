"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionSerializationErrors.scenarioActionSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionSerializationError
    target = ScenarioActionTarget()
    mothers = (ClassSerializationError, ScenarioActionError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioActionSerializationError",
        "event": "scenario action serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario action serialization error",
        "classDescription": "class contained all basic information/functinality of all scenario action serialization error of the core"
    }
