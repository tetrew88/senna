"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedRegisterScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterScenario
    target = ScenarioTarget()
    mothers = (ScenarioStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "scenarioStorageError",
        "event": "failed register scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register scenario error",
        "classDescription": "class contained all basic information/functinality of a failed register scenario error"
    }
