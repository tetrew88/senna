"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.systemStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStorageError
    target = SystemTarget()
    mothers = (ClassStorageError, SystemError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "systemStorageError",
        "event": "system storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system storage error",
        "classDescription": "class contained all basic information/functinality of all system storage error of the core"
    }
