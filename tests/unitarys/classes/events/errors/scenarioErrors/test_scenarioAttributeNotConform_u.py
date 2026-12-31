"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioAttributeNotConform
    target = ScenarioTarget()
    mothers = (ClassAttributeNotConform, ScenarioError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "scenarioError",
        "event": "scenario attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of scenario attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a scenario attribute not conform error"
    }
