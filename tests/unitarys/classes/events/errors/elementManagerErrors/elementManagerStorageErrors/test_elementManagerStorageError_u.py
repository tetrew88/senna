"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.elementManagerStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerStorageError
    target = ElementManagerTarget()
    mothers = (ClassStorageError, ElementManagerError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "elementManagerStorageError",
        "event": "element manager storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element manager storage error",
        "classDescription": "class contained all basic information/functinality of all element manager storage error of the core"
    }