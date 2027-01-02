"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.interfaceStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceStorageError
    target = InterfaceTarget()
    mothers = (ClassStorageError, InterfaceError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "interfaceStorageError",
        "event": "interface storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of interface storage error",
        "classDescription": "class contained all basic information/functinality of all interface storage error of the core"
    }
