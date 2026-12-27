"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_operatingSystemChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = OperatingSystemChecksumVerified
    target = OperatingSystemTarget()
    mothers = (SystemComponentChecksumVerified, OperatingSystemAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "operatingSystemAccessEvent",
        "event": "operating system checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system checksum verified event",
        "classDescription": "class contained all basic information/functinality of an operating system checksum verified event"
    }
