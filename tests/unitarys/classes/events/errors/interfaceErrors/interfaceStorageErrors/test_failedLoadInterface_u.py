"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedLoadInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadInterface
    target = InterfaceTarget()
    mothers = (InterfaceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "interfaceStorageError",
        "event": "failed load interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load interface error",
        "classDescription": "class contained all basic information/functinality of a failed load interface error"
    }
