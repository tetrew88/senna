"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerAccessEvents.programmedTaskManagerChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskManagerChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ProgrammedTaskManagerChecksumVerified
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "programmedTaskManagerAccessEvent",
        "event": "programmed task manager checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager checksum verified event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager checksum verified event"
    }
