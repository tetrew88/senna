"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorAccessEvents.exteriorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_exteriorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ExteriorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ExteriorChecksumVerified
    target = ExteriorTarget()
    mothers = (PlaceChecksumVerified, ExteriorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "exteriorAccessEvent",
        "event": "exterior checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior checksum verified event",
        "classDescription": "class contained all basic information/functinality of an exterior checksum verified event"
    }