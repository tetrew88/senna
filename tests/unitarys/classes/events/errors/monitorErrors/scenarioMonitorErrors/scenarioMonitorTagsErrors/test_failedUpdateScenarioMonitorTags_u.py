"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.failedUpdateScenarioMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioMonitorTags
    target = ScenarioMonitorTarget()
    mothers = (FailedUpdateMonitorTags, ScenarioMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "scenarioMonitorTagsError",
        "event": "failed update scenario monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario monitor tags error"
    }
