"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.invalidSennaHostChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidSennaHostChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidSennaHostChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidSennaHostChecksum
    target = SennaHostTarget()
    mothers = (InvalidHostChecksum, SennaHostAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "sennaHostAccessError",
        "event": "invalid senna host checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid senna host checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid senna host checksum error"
    }
