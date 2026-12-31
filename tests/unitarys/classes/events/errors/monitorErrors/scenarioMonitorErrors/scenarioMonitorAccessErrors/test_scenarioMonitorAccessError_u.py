"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.scenarioMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorAccessError
    target = ScenarioMonitorTarget()
    mothers = (MonitorAccessError, ScenarioMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioMonitorAccessError",
        "event": "scenario monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario monitor access error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor access error"
    }
