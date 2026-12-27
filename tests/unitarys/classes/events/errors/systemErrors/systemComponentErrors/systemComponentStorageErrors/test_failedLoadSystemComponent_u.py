"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedLoadSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "systemComponentStorageError",
        "event": "failed load system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load system component error",
        "classDescription": "class contained all basic information/functinality of a failed load system component error"
    }
