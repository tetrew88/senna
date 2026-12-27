"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.invalidOperatingSystemChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidOperatingSystemChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidOperatingSystemChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidOperatingSystemChecksum
    target = OperatingSystemTarget()
    mothers = (InvalidSystemComponentChecksum, OperatingSystemAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "operatingSystemAccessError",
        "event": "invalid operating system checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid operating system checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid operating system checksum error"
    }
