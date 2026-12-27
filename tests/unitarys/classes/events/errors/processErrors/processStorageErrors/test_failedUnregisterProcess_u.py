"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedUnregisterProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterProcess
    target = ProcessTarget()
    mothers = (ProcessStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "processStorageError",
        "event": "failed unregister process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister process error",
        "classDescription": "class contained all basic information/functinality of a failed unregister process error"
    }
