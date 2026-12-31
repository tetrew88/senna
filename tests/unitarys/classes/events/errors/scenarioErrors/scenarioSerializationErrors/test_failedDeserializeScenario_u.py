"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioSerializationErrors.failedDeserializeScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeScenario
    target = ScenarioTarget()
    mothers = (ScenarioSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioSerializationError",
        "event": "failed deserialize scenario",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize scenario error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize scenario error"
    }
