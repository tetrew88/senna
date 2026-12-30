"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.domicileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileStorageError
    target = DomicileTarget()
    mothers = (ClassStorageError, DomicileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "domicileStorageError",
        "event": "domicile storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile storage error",
        "classDescription": "class contained all basic information/functinality of all domicile storage error of the core"
    }