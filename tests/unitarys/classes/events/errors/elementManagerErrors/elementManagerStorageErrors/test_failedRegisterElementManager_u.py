"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.failedRegisterElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "elementManagerStorageError",
        "event": "failed register element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register element manager error",
        "classDescription": "class contained all basic information/functinality of a failed register element manager error"
    }