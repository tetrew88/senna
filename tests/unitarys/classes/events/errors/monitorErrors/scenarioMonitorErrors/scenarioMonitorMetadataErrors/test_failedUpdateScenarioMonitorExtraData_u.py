"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.failedUpdateScenarioMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioMonitorExtraData
    target = ScenarioMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, ScenarioMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "scenarioMonitorMetadataError",
        "event": "failed update scenario monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario monitor extra data error"
    }
