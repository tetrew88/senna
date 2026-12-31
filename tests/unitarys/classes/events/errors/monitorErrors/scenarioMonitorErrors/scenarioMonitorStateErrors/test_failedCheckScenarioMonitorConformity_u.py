"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedCheckScenarioMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioMonitorConformity
    target = ScenarioMonitorTarget()
    mothers = (FailedCheckMonitorConformity, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioMonitorStateError",
        "event": "failed check scenario monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario monitor conformity error"
    }
