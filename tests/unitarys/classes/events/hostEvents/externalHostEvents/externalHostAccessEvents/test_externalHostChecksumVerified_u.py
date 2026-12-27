"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostAccessEvents.externalHostChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_externalHostChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ExternalHostChecksumVerified
    target = ExternalHostTarget()
    mothers = (HostChecksumVerified, ExternalHostAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "externalHostAccessEvent",
        "event": "external host checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host checksum verified event",
        "classDescription": "class contained all basic information/functinality of an external host checksum verified event"
    }
