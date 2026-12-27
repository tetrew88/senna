"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedUnregisterOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedUnregisterSystemComponent, OperatingSystemStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "operatingSystemStorageError",
        "event": "failed unregister operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister operating system error",
        "classDescription": "class contained all basic information/functinality of a failed unregister operating system error"
    }
