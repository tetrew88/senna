"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionSerializationErrors.failedDeserializeScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioConditionSerializationError",
        "event": "failed deserialize scenario condition",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize scenario condition error"
    }
