"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerTagsErrors.failedRemoveScenarioTriggerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveScenarioTriggerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveScenarioTriggerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveScenarioTriggerTag
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "scenarioTriggerTagsError",
        "event": "failed remove scenario trigger tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove scenario trigger tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove scenario trigger tag error"
    }
