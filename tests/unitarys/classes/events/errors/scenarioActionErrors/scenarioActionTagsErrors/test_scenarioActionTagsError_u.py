"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.scenarioActionTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionTagsError
    target = ScenarioActionTarget()
    mothers = (ClassTagsError, ScenarioActionError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "scenarioActionTagsError",
        "event": "scenario action tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario action tags error",
        "classDescription": "class contained all basic information/functinality of all scenario action tags error of the core"
    }
