"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionSerializationErrors.failedSerializeScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioActionSerializationError",
        "event": "failed serialize scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed serialize scenario action error"
    }
