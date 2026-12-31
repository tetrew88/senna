"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.failedUpdateScenarioMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioMonitorSourceName
    target = ScenarioMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, ScenarioMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "scenarioMonitorMetadataError",
        "event": "failed update scenario monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario monitor source name error"
    }
