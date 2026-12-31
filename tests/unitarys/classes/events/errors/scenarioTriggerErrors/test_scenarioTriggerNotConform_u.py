"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerNotConform
    target = ScenarioTriggerTarget()
    mothers = (ClassNotConform, ScenarioTriggerError)
    defaultValues = {
        "eventType": "scenarioTriggerError",
        "event": "scenario trigger not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of scenario trigger not conform error",
        "classDescription": "class contained all basic information/functinality of a scenario trigger not conform error"
    }
