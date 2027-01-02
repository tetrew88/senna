"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationAccessEvents.personAuthorizationChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_personAuthorizationChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = PersonAuthorizationChecksumVerified
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personAuthorizationAccessEvent",
        "event": "person authorization checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization checksum verified event",
        "classDescription": "class contained all basic information/functinality of a person authorization checksum verified event"
    }
