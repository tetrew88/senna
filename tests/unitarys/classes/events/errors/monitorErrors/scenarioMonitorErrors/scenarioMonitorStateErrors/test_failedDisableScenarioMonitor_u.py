"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedDisableScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedDisableMonitor, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioMonitorStateError",
        "event": "failed disable scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable scenario monitor error"
    }
