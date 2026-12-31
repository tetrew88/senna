"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedCheckScenarioTriggerConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioTriggerConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioTriggerConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioTriggerConformity
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioTriggerStateError",
        "event": "failed check scenario trigger conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario trigger conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario trigger conformity error"
    }
