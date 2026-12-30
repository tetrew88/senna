"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedUnregisterPlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterPlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterPlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterPlace
    target = PlaceTarget()
    mothers = (PlaceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "placeStorageError",
        "event": "failed unregister place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister place error",
        "classDescription": "class contained all basic information/functinality of a failed unregister place error"
    }