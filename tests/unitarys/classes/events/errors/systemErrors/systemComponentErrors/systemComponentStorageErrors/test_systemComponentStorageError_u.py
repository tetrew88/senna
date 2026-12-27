"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.systemComponentStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentStorageError
    target = SystemComponentTarget()
    mothers = (ClassStorageError, SystemComponentError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "systemComponentStorageError",
        "event": "system component storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system component storage error",
        "classDescription": "class contained all basic information/functinality of all system component storage error of the core"
    }
