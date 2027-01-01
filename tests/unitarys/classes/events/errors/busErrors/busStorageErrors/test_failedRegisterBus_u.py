"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.failedRegisterBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterBus
    target = BusTarget()
    mothers = (BusStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "busStorageError",
        "event": "failed register bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register bus error",
        "classDescription": "class contained all basic information/functinality of a failed register bus error"
    }
