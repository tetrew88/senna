"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedLoadScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedLoadMonitor, ScenarioMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "scenarioMonitorStorageError",
        "event": "failed load scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load scenario monitor error"
    }
