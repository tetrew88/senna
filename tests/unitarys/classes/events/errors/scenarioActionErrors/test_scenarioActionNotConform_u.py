"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionNotConform
    target = ScenarioActionTarget()
    mothers = (ClassNotConform, ScenarioActionError)
    defaultValues = {
        "eventType": "scenarioActionError",
        "event": "scenario action not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of scenario action not conform error",
        "classDescription": "class contained all basic information/functinality of a scenario action not conform error"
    }
