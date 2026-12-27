"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.operatingSystemStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemStorageError
    target = OperatingSystemTarget()
    mothers = (SystemComponentStorageError, OperatingSystemError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "operatingSystemStorageError",
        "event": "operating system storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of operating system storage error",
        "classDescription": "class contained all basic information/functinality of an operating system storage error"
    }
