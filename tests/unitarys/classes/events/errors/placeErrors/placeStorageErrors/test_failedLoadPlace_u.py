"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedLoadPlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadPlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadPlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadPlace
    target = PlaceTarget()
    mothers = (PlaceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "placeStorageError",
        "event": "failed load place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load place error",
        "classDescription": "class contained all basic information/functinality of a failed load place error"
    }