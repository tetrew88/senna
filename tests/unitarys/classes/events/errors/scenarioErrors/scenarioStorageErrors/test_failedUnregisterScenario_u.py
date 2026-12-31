"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedUnregisterScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterScenario
    target = ScenarioTarget()
    mothers = (ScenarioStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "scenarioStorageError",
        "event": "failed unregister scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister scenario error",
        "classDescription": "class contained all basic information/functinality of a failed unregister scenario error"
    }
