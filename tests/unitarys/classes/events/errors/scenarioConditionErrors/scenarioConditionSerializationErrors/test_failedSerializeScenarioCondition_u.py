"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionSerializationErrors.failedSerializeScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioConditionSerializationError",
        "event": "failed serialize scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed serialize scenario condition error"
    }
