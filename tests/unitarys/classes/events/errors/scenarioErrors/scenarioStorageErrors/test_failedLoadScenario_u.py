"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedLoadScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadScenario
    target = ScenarioTarget()
    mothers = (ScenarioStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "scenarioStorageError",
        "event": "failed load scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load scenario error",
        "classDescription": "class contained all basic information/functinality of a failed load scenario error"
    }
