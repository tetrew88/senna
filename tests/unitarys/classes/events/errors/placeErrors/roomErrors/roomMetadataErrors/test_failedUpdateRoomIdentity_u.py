"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRoomIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRoomIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRoomIdentity
    target = RoomTarget()
    mothers = (FailedUpdatePlaceIdentity, RoomMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "roomMetadataError",
        "event": "failed update room identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update room identity error",
        "classDescription": "class contained all basic information/functinality of a failed update room identity error"
    }