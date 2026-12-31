"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.scenarioMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorAccessDenied
    target = ScenarioMonitorTarget()
    mothers = (MonitorAccessDenied, ScenarioMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioMonitorAccessError",
        "event": "scenario monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of scenario monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor access denied error"
    }
