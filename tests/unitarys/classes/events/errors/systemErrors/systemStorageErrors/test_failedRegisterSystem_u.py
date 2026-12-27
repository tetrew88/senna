"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedRegisterSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterSystem
    target = SystemTarget()
    mothers = (SystemStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "systemStorageError",
        "event": "failed register system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register system error",
        "classDescription": "class contained all basic information/functinality of a failed register system error"
    }
