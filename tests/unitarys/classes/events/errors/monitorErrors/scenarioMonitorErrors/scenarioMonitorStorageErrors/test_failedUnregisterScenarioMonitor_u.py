"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedUnregisterScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedUnregisterMonitor, ScenarioMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "scenarioMonitorStorageError",
        "event": "failed unregister scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister scenario monitor error"
    }
