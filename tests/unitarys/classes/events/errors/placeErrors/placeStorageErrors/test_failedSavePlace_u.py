"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedSavePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSavePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSavePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSavePlace
    target = PlaceTarget()
    mothers = (PlaceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "placeStorageError",
        "event": "failed save place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save place error",
        "classDescription": "class contained all basic information/functinality of a failed save place error"
    }