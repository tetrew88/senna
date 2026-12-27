"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.classStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassStorageError
    target = MainClassTarget()
    mothers = (ClassStorageEvent, ClassError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "classStorageError",
        "event": "class storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of class storage error",
        "classDescription": "class contained all basic information/functinality of all class storage error of the core"
    }
