"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.failedCheckRoomChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckRoomChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckRoomChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckRoomChecksum
    target = RoomTarget()
    mothers = (FailedCheckPlaceChecksum, RoomAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "roomAccessError",
        "event": "failed check room checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check room checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check room checksum error"
    }