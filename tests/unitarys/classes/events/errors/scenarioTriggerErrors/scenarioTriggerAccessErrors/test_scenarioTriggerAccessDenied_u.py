"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.scenarioTriggerAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerAccessDenied
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioTriggerAccessError",
        "event": "scenario trigger access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of scenario trigger access denied error",
        "classDescription": "class contained all basic information/functinality of a scenario trigger access denied error"
    }
