"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedActivateScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedActivateMonitor, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioMonitorStateError",
        "event": "failed activate scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate scenario monitor error"
    }
