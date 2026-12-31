"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.failedLoadElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "elementManagerStorageError",
        "event": "failed load element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load element manager error",
        "classDescription": "class contained all basic information/functinality of a failed load element manager error"
    }