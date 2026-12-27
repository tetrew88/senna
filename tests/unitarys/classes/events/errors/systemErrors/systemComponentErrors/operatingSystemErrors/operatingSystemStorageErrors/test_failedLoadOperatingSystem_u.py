"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedLoadOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedLoadSystemComponent, OperatingSystemStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "operatingSystemStorageError",
        "event": "failed load operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load operating system error",
        "classDescription": "class contained all basic information/functinality of a failed load operating system error"
    }
