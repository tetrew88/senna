"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.failedUnregisterElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "elementManagerStorageError",
        "event": "failed unregister element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister element manager error",
        "classDescription": "class contained all basic information/functinality of a failed unregister element manager error"
    }