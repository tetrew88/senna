"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceAccessEvents.protocolDeviceChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_protocolDeviceChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ProtocolDeviceChecksumVerified
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "protocolDeviceAccessEvent",
        "event": "protocol device checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device checksum verified event",
        "classDescription": "class contained all basic information/functinality of a protocol device checksum verified event"
    }