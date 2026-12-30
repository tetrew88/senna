"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomSerializationErrors.failedSerializeRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeRoom
    target = RoomTarget()
    mothers = (FailedSerializePlace, RoomSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "roomSerializationError",
        "event": "failed serialize room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize room error",
        "classDescription": "class contained all basic information/functinality of a failed serialize room error"
    }