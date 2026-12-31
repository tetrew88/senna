"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerSerializationErrors.failedDeserializeScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioTriggerSerializationError",
        "event": "failed deserialize scenario trigger",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize scenario trigger error"
    }
