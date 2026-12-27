"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedSaveProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveProcess
    target = ProcessTarget()
    mothers = (ProcessStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "processStorageError",
        "event": "failed save process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save process error",
        "classDescription": "class contained all basic information/functinality of a failed save process error"
    }
