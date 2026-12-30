"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomSerializationErrors.failedDeserializeRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeRoom
    target = RoomTarget()
    mothers = (FailedDeserializePlace, RoomSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "roomSerializationError",
        "event": "failed deserialize room",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize room error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize room error"
    }