"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedRegisterInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterInterface
    target = InterfaceTarget()
    mothers = (InterfaceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "interfaceStorageError",
        "event": "failed register interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register interface error",
        "classDescription": "class contained all basic information/functinality of a failed register interface error"
    }
