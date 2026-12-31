"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerSerializationErrors.failedSerializeScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioTriggerSerializationError",
        "event": "failed serialize scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed serialize scenario trigger error"
    }
