"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedRegisterExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterExterior
    target = ExteriorTarget()
    mothers = (FailedRegisterPlace, ExteriorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "exteriorStorageError",
        "event": "failed register exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register exterior error",
        "classDescription": "class contained all basic information/functinality of a failed register exterior error"
    }