"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorAttributeNotConform
    target = ScenarioMonitorTarget()
    mothers = (MonitorAttributeNotConform, ScenarioMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "scenarioMonitorError",
        "event": "scenario monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of scenario monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor attribute not conform error"
    }
