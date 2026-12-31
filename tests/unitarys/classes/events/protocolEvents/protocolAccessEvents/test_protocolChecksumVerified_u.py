"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolAccessEvents.protocolChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_protocolChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ProtocolChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ProtocolChecksumVerified
    target = ProtocolTarget()
    mothers = (ProtocolAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "protocolAccessEvent",
        "event": "protocol checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol checksum verified event",
        "classDescription": "class contained all basic information/functinality of a protocol checksum verified event"
    }