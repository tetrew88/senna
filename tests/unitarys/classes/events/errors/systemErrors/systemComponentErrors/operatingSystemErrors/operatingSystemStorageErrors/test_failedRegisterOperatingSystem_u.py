"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedRegisterOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedRegisterSystemComponent, OperatingSystemStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "operatingSystemStorageError",
        "event": "failed register operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register operating system error",
        "classDescription": "class contained all basic information/functinality of a failed register operating system error"
    }
