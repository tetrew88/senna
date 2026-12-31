"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerAttributeNotConform
    target = ScenarioTriggerTarget()
    mothers = (ClassAttributeNotConform, ScenarioTriggerError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "scenarioTriggerError",
        "event": "scenario trigger attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of scenario trigger attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a scenario trigger attribute not conform error"
    }
