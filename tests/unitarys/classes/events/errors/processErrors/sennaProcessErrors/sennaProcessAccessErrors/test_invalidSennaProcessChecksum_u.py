"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.invalidSennaProcessChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidSennaProcessChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidSennaProcessChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidSennaProcessChecksum
    target = SennaProcessTarget()
    mothers = (InvalidProcessChecksum, SennaProcessAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "sennaProcessAccessError",
        "event": "invalid senna process checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid senna process checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid senna process checksum error"
    }
