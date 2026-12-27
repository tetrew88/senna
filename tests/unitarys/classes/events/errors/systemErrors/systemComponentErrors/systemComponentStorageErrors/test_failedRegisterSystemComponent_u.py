"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedRegisterSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "systemComponentStorageError",
        "event": "failed register system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register system component error",
        "classDescription": "class contained all basic information/functinality of a failed register system component error"
    }
