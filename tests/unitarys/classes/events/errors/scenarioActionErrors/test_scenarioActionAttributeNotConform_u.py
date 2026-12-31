"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionAttributeNotConform
    target = ScenarioActionTarget()
    mothers = (ClassAttributeNotConform, ScenarioActionError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "scenarioActionError",
        "event": "scenario action attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of scenario action attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a scenario action attribute not conform error"
    }
