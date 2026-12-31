"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerReadOnlyError
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioTriggerStateError",
        "event": "scenario trigger read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario trigger read only error",
        "classDescription": "class contained all basic information/functinality of a scenario trigger read only error"
    }
