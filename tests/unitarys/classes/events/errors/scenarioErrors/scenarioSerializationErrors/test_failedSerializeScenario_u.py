"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioSerializationErrors.failedSerializeScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeScenario
    target = ScenarioTarget()
    mothers = (ScenarioSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioSerializationError",
        "event": "failed serialize scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize scenario error",
        "classDescription": "class contained all basic information/functinality of a failed serialize scenario error"
    }
