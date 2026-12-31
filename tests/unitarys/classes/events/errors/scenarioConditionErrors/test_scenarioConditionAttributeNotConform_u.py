"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionAttributeNotConform
    target = ScenarioConditionTarget()
    mothers = (ClassAttributeNotConform, ScenarioConditionError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "scenarioConditionError",
        "event": "scenario condition attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of scenario condition attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a scenario condition attribute not conform error"
    }
