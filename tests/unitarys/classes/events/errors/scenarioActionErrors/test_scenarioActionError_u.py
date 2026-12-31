"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionError
    target = ScenarioActionTarget()
    mothers = (ScenarioActionEvent, ClassError)
    defaultValues = {
        "eventType": "scenarioActionError",
        "event": "scenario action error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action error",
        "classDescription": "class contained all basic information/functinality of all scenario action error of the core"
    }
