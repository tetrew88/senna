"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionSerializationErrors.failedDeserializeScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioActionSerializationError",
        "event": "failed deserialize scenario action",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize scenario action error"
    }
