"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.scenarioTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTagsError
    target = ScenarioTarget()
    mothers = (ClassTagsError, ScenarioError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "scenarioTagsError",
        "event": "scenario tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario tags error",
        "classDescription": "class contained all basic information/functinality of all scenario tags error of the core"
    }
