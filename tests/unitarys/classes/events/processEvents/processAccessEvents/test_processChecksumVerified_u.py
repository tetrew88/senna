"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processAccessEvents.processChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_processChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ProcessChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ProcessChecksumVerified
    target = ProcessTarget()
    mothers = (ProcessAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "processAccessEvent",
        "event": "process checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process checksum verified event",
        "classDescription": "class contained all basic information/functinality of a process checksum verified event"
    }
