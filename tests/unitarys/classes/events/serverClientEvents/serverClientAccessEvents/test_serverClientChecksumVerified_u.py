"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientAccessEvents.serverClientChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_serverClientChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ServerClientChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ServerClientChecksumVerified
    target = ServerClientTarget()
    mothers = (ServerClientAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "serverClientAccessEvent",
        "event": "server client checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client checksum verified event",
        "classDescription": "class contained all basic information/functinality of a server client checksum verified event"
    }
