"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.failedUpdateScenarioMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioMonitorDescription
    target = ScenarioMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, ScenarioMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "scenarioMonitorMetadataError",
        "event": "failed update scenario monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario monitor description error"
    }
