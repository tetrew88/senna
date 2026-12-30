"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomAccessEvents.roomChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_roomChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the RoomChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = RoomChecksumVerified
    target = RoomTarget()
    mothers = (PlaceChecksumVerified, RoomAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "roomAccessEvent",
        "event": "room checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room checksum verified event",
        "classDescription": "class contained all basic information/functinality of a room checksum verified event"
    }