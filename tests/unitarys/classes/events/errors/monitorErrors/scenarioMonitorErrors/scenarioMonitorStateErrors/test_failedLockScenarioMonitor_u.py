"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedLockScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedLockMonitor, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioMonitorStateError",
        "event": "failed lock scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock scenario monitor error"
    }
