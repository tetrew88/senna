"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.failedLoadRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadRoom
    target = RoomTarget()
    mothers = (FailedLoadPlace, RoomStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "roomStorageError",
        "event": "failed load room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load room error",
        "classDescription": "class contained all basic information/functinality of a failed load room error"
    }