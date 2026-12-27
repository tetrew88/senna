"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedUnregisterSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterSystem
    target = SystemTarget()
    mothers = (SystemStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "systemStorageError",
        "event": "failed unregister system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister system error",
        "classDescription": "class contained all basic information/functinality of a failed unregister system error"
    }
