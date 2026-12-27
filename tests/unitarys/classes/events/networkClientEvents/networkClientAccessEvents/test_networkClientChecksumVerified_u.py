"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientAccessEvents.networkClientChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_networkClientChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = NetworkClientChecksumVerified
    target = NetworkClientTarget()
    mothers = (NetworkClientAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "networkClientAccessEvent",
        "event": "network client checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client checksum verified event",
        "classDescription": "class contained all basic information/functinality of a network client checksum verified event"
    }
