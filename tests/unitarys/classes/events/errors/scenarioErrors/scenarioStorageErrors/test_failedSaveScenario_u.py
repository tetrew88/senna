"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedSaveScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveScenario
    target = ScenarioTarget()
    mothers = (ScenarioStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "scenarioStorageError",
        "event": "failed save scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save scenario error",
        "classDescription": "class contained all basic information/functinality of a failed save scenario error"
    }
