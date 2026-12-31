"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.failedSaveElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "elementManagerStorageError",
        "event": "failed save element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save element manager error",
        "classDescription": "class contained all basic information/functinality of a failed save element manager error"
    }