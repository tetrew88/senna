"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerAccessEvents.networkServerChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_networkServerChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = NetworkServerChecksumVerified
    target = NetworkServerTarget()
    mothers = (NetworkServerAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "networkServerAccessEvent",
        "event": "network server checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server checksum verified event",
        "classDescription": "class contained all basic information/functinality of a network server checksum verified event"
    }
