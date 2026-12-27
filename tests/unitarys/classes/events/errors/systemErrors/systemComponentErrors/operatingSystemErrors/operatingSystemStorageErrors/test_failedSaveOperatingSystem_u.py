"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedSaveOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedSaveSystemComponent, OperatingSystemStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "operatingSystemStorageError",
        "event": "failed save operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save operating system error",
        "classDescription": "class contained all basic information/functinality of a failed save operating system error"
    }
