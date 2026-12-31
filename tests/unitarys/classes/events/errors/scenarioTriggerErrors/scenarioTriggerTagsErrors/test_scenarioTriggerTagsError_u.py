"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerTagsErrors.scenarioTriggerTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerTagsError
    target = ScenarioTriggerTarget()
    mothers = (ClassTagsError, ScenarioTriggerError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "scenarioTriggerTagsError",
        "event": "scenario trigger tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario trigger tags error",
        "classDescription": "class contained all basic information/functinality of all scenario trigger tags error of the core"
    }
