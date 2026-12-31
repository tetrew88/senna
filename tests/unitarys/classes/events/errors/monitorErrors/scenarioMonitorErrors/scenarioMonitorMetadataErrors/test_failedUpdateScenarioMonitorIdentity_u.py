"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.failedUpdateScenarioMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioMonitorIdentity
    target = ScenarioMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, ScenarioMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "scenarioMonitorMetadataError",
        "event": "failed update scenario monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario monitor identity error"
    }
