"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.elementStorageStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageStorageError
    target = ElementStorageTarget()
    mothers = (ClassStorageError, ElementStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "elementStorageStorageError",
        "event": "element storage storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element storage storage error",
        "classDescription": "class contained all basic information/functinality of all element storage storage error of the core"
    }