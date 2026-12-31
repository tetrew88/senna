"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAccessErrors.scenarioActionAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionAccessError
    target = ScenarioActionTarget()
    mothers = (ClassAccessError, ScenarioActionError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioActionAccessError",
        "event": "scenario action access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario action access error",
        "classDescription": "class contained all basic information/functinality of all scenario action access error of the core"
    }
