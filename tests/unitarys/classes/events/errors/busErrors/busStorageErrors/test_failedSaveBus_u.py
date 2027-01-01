"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.failedSaveBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveBus
    target = BusTarget()
    mothers = (BusStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "busStorageError",
        "event": "failed save bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save bus error",
        "classDescription": "class contained all basic information/functinality of a failed save bus error"
    }
