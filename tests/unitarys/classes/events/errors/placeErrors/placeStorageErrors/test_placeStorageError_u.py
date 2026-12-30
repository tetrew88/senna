"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.placeStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceStorageError
    target = PlaceTarget()
    mothers = (ClassStorageError, PlaceError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "placeStorageError",
        "event": "place storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place storage error",
        "classDescription": "class contained all basic information/functinality of all place storage error of the core"
    }