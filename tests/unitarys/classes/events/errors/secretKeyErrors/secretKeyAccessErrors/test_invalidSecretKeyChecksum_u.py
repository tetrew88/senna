"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.invalidSecretKeyChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidSecretKeyChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidSecretKeyChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidSecretKeyChecksum
    target = SecretKeyTarget()
    mothers = (SecretKeyAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "secretKeyAccessError",
        "event": "invalid secret key checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid secret key checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid secret key checksum error"
    }
