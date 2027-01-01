"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.failedLoadBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadBus
    target = BusTarget()
    mothers = (BusStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "busStorageError",
        "event": "failed load bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load bus error",
        "classDescription": "class contained all basic information/functinality of a failed load bus error"
    }
