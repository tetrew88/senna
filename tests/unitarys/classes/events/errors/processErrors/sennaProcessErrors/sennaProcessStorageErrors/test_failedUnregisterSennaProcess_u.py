"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedUnregisterSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedUnregisterProcess, SennaProcessStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "sennaProcessStorageError",
        "event": "failed unregister senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister senna process error",
        "classDescription": "class contained all basic information/functinality of a failed unregister senna process error"
    }
