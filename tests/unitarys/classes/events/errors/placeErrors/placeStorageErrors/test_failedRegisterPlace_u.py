"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedRegisterPlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterPlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterPlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterPlace
    target = PlaceTarget()
    mothers = (PlaceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "placeStorageError",
        "event": "failed register place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register place error",
        "classDescription": "class contained all basic information/functinality of a failed register place error"
    }