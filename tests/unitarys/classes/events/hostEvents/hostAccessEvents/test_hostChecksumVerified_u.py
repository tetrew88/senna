"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostAccessEvents.hostChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_hostChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the HostChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = HostChecksumVerified
    target = HostTarget()
    mothers = (HostAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "hostAccessEvent",
        "event": "host checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host checksum verified event",
        "classDescription": "class contained all basic information/functinality of a host checksum verified event"
    }
