"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.invalidProgrammedTaskManagerChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidProgrammedTaskManagerChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidProgrammedTaskManagerChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidProgrammedTaskManagerChecksum
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "programmedTaskManagerAccessError",
        "event": "invalid programmed task manager checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid programmed task manager checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid programmed task manager checksum error"
    }
