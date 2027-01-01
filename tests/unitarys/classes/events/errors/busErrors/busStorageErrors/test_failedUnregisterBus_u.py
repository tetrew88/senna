"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.failedUnregisterBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterBus
    target = BusTarget()
    mothers = (BusStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "busStorageError",
        "event": "failed unregister bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister bus error",
        "classDescription": "class contained all basic information/functinality of a failed unregister bus error"
    }
