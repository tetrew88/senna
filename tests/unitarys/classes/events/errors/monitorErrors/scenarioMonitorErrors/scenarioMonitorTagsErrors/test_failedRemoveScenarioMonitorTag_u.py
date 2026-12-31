"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.failedRemoveScenarioMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveScenarioMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveScenarioMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveScenarioMonitorTag
    target = ScenarioMonitorTarget()
    mothers = (FailedRemoveMonitorTag, ScenarioMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "scenarioMonitorTagsError",
        "event": "failed remove scenario monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove scenario monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove scenario monitor tag error"
    }
