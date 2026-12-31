"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.failedUpdateScenarioActionTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioActionTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioActionTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioActionTags
    target = ScenarioActionTarget()
    mothers = (ScenarioActionTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "scenarioActionTagsError",
        "event": "failed update scenario action tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario action tags error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario action tags error"
    }
