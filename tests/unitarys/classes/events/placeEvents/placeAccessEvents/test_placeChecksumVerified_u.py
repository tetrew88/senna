"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeAccessEvents.placeChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_placeChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the PlaceChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = PlaceChecksumVerified
    target = PlaceTarget()
    mothers = (PlaceAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "placeAccessEvent",
        "event": "place checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place checksum verified event",
        "classDescription": "class contained all basic information/functinality of a place checksum verified event"
    }