"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.scenarioMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorStorageError
    target = ScenarioMonitorTarget()
    mothers = (MonitorStorageError, ScenarioMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "scenarioMonitorStorageError",
        "event": "scenario monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario monitor storage error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor storage error"
    }
