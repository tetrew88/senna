"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightAccessEvents.userRightChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_userRightChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the UserRightChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = UserRightChecksumVerified
    target = UserRightTarget()
    mothers = (UserRightAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "userRightAccessEvent",
        "event": "user right checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right checksum verified event",
        "classDescription": "class contained all basic information/functinality of a user right checksum verified event"
    }
