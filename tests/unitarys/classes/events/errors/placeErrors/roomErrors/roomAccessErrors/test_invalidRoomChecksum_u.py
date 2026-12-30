"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.invalidRoomChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidRoomChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidRoomChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidRoomChecksum
    target = RoomTarget()
    mothers = (InvalidPlaceChecksum, RoomAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "roomAccessError",
        "event": "invalid room checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid room checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid room checksum error"
    }