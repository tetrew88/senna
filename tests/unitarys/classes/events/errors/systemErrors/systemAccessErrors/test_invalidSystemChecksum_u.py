"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.invalidSystemChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidSystemChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidSystemChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidSystemChecksum
    target = SystemTarget()
    mothers = (SystemAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemAccessError",
        "event": "invalid system checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid system checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid system checksum error"
    }
