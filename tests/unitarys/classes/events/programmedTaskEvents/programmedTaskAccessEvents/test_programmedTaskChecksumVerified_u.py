"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskAccessEvents.programmedTaskChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ProgrammedTaskChecksumVerified
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "programmedTaskAccessEvent",
        "event": "programmed task checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task checksum verified event",
        "classDescription": "class contained all basic information/functinality of a programmed task checksum verified event"
    }
