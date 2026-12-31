"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.scenarioAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioAccessError
    target = ScenarioTarget()
    mothers = (ClassAccessError, ScenarioError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioAccessError",
        "event": "scenario access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario access error",
        "classDescription": "class contained all basic information/functinality of all scenario access error of the core"
    }
