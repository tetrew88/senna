"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedCheckScenarioActionConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioActionConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioActionConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioActionConformity
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioActionStateError",
        "event": "failed check scenario action conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario action conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario action conformity error"
    }
