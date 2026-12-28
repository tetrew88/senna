"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedSaveSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedSaveProcess, SennaProcessStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "sennaProcessStorageError",
        "event": "failed save senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save senna process error",
        "classDescription": "class contained all basic information/functinality of a failed save senna process error"
    }
