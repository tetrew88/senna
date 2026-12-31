"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedUnlockScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedUnlockMonitor, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioMonitorStateError",
        "event": "failed unlock scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock scenario monitor error"
    }
