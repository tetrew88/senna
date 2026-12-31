"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.failedInspectScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "scenarioTriggerAccessError",
        "event": "failed inspect scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed inspect scenario trigger error"
    }
