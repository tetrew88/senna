"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedLoadSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadSystem
    target = SystemTarget()
    mothers = (SystemStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "systemStorageError",
        "event": "failed load system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load system error",
        "classDescription": "class contained all basic information/functinality of a failed load system error"
    }
