"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAccessErrors.scenarioActionAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionAccessDenied
    target = ScenarioActionTarget()
    mothers = (ScenarioActionAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioActionAccessError",
        "event": "scenario action access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of scenario action access denied error",
        "classDescription": "class contained all basic information/functinality of a scenario action access denied error"
    }
