"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedUnregisterInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterInterface
    target = InterfaceTarget()
    mothers = (InterfaceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "interfaceStorageError",
        "event": "failed unregister interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister interface error",
        "classDescription": "class contained all basic information/functinality of a failed unregister interface error"
    }
