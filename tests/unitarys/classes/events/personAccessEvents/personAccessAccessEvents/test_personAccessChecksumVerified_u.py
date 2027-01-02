"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessAccessEvents.personAccessChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_personAccessChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = PersonAccessChecksumVerified
    target = PersonAccessTarget()
    mothers = (PersonAccessAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personAccessAccessEvent",
        "event": "person access checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access checksum verified event",
        "classDescription": "class contained all basic information/functinality of a person access checksum verified event"
    }
