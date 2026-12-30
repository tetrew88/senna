"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.invalidProgrammedTaskChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidProgrammedTaskChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidProgrammedTaskChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidProgrammedTaskChecksum
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "programmedTaskAccessError",
        "event": "invalid programmed task checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid programmed task checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid programmed task checksum error"
    }
