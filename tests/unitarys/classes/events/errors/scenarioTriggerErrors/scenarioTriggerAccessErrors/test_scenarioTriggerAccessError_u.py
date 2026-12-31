"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.scenarioTriggerAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerAccessError
    target = ScenarioTriggerTarget()
    mothers = (ClassAccessError, ScenarioTriggerError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioTriggerAccessError",
        "event": "scenario trigger access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario trigger access error",
        "classDescription": "class contained all basic information/functinality of all scenario trigger access error of the core"
    }
