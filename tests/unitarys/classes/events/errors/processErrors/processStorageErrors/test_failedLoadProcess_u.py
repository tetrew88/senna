"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedLoadProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadProcess
    target = ProcessTarget()
    mothers = (ProcessStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "processStorageError",
        "event": "failed load process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load process error",
        "classDescription": "class contained all basic information/functinality of a failed load process error"
    }
