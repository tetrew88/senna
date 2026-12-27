"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.invalidHostChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidHostChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidHostChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidHostChecksum
    target = HostTarget()
    mothers = (HostAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "hostAccessError",
        "event": "invalid host checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid host checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid host checksum error"
    }
