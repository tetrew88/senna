"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionTagsErrors.scenarioConditionTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionTagsError
    target = ScenarioConditionTarget()
    mothers = (ClassTagsError, ScenarioConditionError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "scenarioConditionTagsError",
        "event": "scenario condition tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario condition tags error",
        "classDescription": "class contained all basic information/functinality of all scenario condition tags error of the core"
    }
