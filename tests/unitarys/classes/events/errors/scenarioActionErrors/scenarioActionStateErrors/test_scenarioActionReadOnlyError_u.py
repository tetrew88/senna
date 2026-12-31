"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionReadOnlyError
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioActionStateError",
        "event": "scenario action read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario action read only error",
        "classDescription": "class contained all basic information/functinality of a scenario action read only error"
    }
