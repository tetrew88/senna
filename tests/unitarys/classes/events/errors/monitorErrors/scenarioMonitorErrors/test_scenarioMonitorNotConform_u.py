"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorNotConform
    target = ScenarioMonitorTarget()
    mothers = (MonitorNotConform, ScenarioMonitorError)
    defaultValues = {
        "eventType": "scenarioMonitorError",
        "event": "scenario monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of scenario monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor not conform error"
    }
