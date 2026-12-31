"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerTagsErrors.failedAddScenarioTriggerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddScenarioTriggerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddScenarioTriggerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddScenarioTriggerTag
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "scenarioTriggerTagsError",
        "event": "failed add scenario trigger tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add scenario trigger tag error",
        "classDescription": "class contained all basic information/functinality of a failed add scenario trigger tag error"
    }
