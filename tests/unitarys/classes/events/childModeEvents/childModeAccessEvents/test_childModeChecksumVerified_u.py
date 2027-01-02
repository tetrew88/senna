"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeAccessEvents.childModeChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_childModeChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ChildModeChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ChildModeChecksumVerified
    target = ChildModeTarget()
    mothers = (ChildModeAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "childModeAccessEvent",
        "event": "child mode checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode checksum verified event",
        "classDescription": "class contained all basic information/functinality of a child mode checksum verified event"
    }
