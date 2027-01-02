"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personAccessEvents.personChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_personChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the PersonChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = PersonChecksumVerified
    target = PersonTarget()
    mothers = (PersonAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personAccessEvent",
        "event": "person checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person checksum verified event",
        "classDescription": "class contained all basic information/functinality of a person checksum verified event"
    }
