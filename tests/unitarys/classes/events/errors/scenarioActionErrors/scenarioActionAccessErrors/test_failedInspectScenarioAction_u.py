"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAccessErrors.failedInspectScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "scenarioActionAccessError",
        "event": "failed inspect scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed inspect scenario action error"
    }
