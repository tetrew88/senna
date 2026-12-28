"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessAccessEvents.externalProcessChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_externalProcessChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ExternalProcessChecksumVerified
    target = ExternalProcessTarget()
    mothers = (ProcessChecksumVerified, ExternalProcessAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "externalProcessAccessEvent",
        "event": "external process checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process checksum verified event",
        "classDescription": "class contained all basic information/functinality of an external process checksum verified event"
    }
