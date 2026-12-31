"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.failedInspectScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedInspectMonitor, ScenarioMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "scenarioMonitorAccessError",
        "event": "failed inspect scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect scenario monitor error"
    }
