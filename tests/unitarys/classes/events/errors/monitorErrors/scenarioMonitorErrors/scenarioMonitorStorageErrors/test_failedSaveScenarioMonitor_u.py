"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedSaveScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedSaveMonitor, ScenarioMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "scenarioMonitorStorageError",
        "event": "failed save scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save scenario monitor error"
    }
