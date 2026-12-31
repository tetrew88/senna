"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerTagsErrors.failedUpdateScenarioTriggerTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioTriggerTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioTriggerTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioTriggerTags
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "scenarioTriggerTagsError",
        "event": "failed update scenario trigger tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario trigger tags error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario trigger tags error"
    }
