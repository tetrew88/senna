"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.scenarioStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioStorageError
    target = ScenarioTarget()
    mothers = (ClassStorageError, ScenarioError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "scenarioStorageError",
        "event": "scenario storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario storage error",
        "classDescription": "class contained all basic information/functinality of all scenario storage error of the core"
    }
