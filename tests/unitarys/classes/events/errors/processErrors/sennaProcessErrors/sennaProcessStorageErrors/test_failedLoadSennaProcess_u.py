"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedLoadSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedLoadProcess, SennaProcessStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "sennaProcessStorageError",
        "event": "failed load senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load senna process error",
        "classDescription": "class contained all basic information/functinality of a failed load senna process error"
    }
