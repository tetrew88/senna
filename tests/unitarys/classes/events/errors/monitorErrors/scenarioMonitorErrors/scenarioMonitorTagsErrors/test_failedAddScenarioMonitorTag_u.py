"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.failedAddScenarioMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddScenarioMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddScenarioMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddScenarioMonitorTag
    target = ScenarioMonitorTarget()
    mothers = (FailedAddMonitorTag, ScenarioMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "scenarioMonitorTagsError",
        "event": "failed add scenario monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add scenario monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add scenario monitor tag error"
    }
