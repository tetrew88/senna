"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userAccessEvents.userChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_userChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the UserChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = UserChecksumVerified
    target = UserTarget()
    mothers = (UserAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "userAccessEvent",
        "event": "user checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user checksum verified event",
        "classDescription": "class contained all basic information/functinality of a user checksum verified event"
    }
