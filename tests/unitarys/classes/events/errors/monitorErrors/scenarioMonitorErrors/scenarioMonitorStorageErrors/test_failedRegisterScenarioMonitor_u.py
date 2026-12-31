"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedRegisterScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedRegisterMonitor, ScenarioMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "scenarioMonitorStorageError",
        "event": "failed register scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register scenario monitor error"
    }
