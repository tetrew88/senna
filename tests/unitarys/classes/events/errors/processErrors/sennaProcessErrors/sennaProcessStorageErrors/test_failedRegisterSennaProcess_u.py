"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedRegisterSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedRegisterProcess, SennaProcessStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "sennaProcessStorageError",
        "event": "failed register senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register senna process error",
        "classDescription": "class contained all basic information/functinality of a failed register senna process error"
    }
