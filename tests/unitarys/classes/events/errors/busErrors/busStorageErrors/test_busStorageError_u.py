"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.busStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusStorageError
    target = BusTarget()
    mothers = (ClassStorageError, BusError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "busStorageError",
        "event": "bus storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bus storage error",
        "classDescription": "class contained all basic information/functinality of all bus storage error of the core"
    }
