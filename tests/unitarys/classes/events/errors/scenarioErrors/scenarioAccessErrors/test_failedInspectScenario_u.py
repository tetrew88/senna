"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.failedInspectScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectScenario
    target = ScenarioTarget()
    mothers = (ScenarioAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "scenarioAccessError",
        "event": "failed inspect scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect scenario error",
        "classDescription": "class contained all basic information/functinality of a failed inspect scenario error"
    }
