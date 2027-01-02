"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceAccessEvents.personPreferenceChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_personPreferenceChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = PersonPreferenceChecksumVerified
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personPreferenceAccessEvent",
        "event": "person preference checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference checksum verified event",
        "classDescription": "class contained all basic information/functinality of a person preference checksum verified event"
    }
