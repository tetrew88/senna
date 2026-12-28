"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.invalidSecretKeyFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidSecretKeyFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidSecretKeyFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidSecretKeyFileChecksum
    target = SecretKeyFileTarget()
    mothers = (InvalidFileChecksum, SecretKeyFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "secretKeyFileAccessError",
        "event": "invalid secret key file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid secret key file checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid secret key file checksum error"
    }
