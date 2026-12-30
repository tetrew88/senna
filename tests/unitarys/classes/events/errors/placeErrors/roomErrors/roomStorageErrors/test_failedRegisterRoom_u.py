"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.failedRegisterRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterRoom
    target = RoomTarget()
    mothers = (FailedRegisterPlace, RoomStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "roomStorageError",
        "event": "failed register room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register room error",
        "classDescription": "class contained all basic information/functinality of a failed register room error"
    }