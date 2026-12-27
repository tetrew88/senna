"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedRegisterProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterProcess
    target = ProcessTarget()
    mothers = (ProcessStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "processStorageError",
        "event": "failed register process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register process error",
        "classDescription": "class contained all basic information/functinality of a failed register process error"
    }
