"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedCheckScenarioConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioConformity
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioStateError",
        "event": "failed check scenario conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario conformity error"
    }
