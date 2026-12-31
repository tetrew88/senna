"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.scenarioAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioAccessDenied
    target = ScenarioTarget()
    mothers = (ScenarioAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioAccessError",
        "event": "scenario access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of scenario access denied error",
        "classDescription": "class contained all basic information/functinality of a scenario access denied error"
    }
