"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.childModeStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeStorageError
    target = ChildModeTarget()
    mothers = (ClassStorageError, ChildModeError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "childModeStorageError",
        "event": "child mode storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of child mode storage error",
        "classDescription": "class contained all basic information/functinality of all child mode storage error of the core"
    }
