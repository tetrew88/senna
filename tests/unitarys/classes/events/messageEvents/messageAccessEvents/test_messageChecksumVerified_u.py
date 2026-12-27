"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageAccessEvents.messageChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_messageChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the MessageChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = MessageChecksumVerified
    target = MessageTarget()
    mothers = (MessageAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "messageAccessEvent",
        "event": "message checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message checksum verified event",
        "classDescription": "class contained all basic information/functinality of a message checksum verified event"
    }
