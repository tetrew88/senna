"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedUnregisterSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "systemComponentStorageError",
        "event": "failed unregister system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister system component error",
        "classDescription": "class contained all basic information/functinality of a failed unregister system component error"
    }
