"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.invalidExternalHostChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidExternalHostChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidExternalHostChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidExternalHostChecksum
    target = ExternalHostTarget()
    mothers = (InvalidHostChecksum, ExternalHostAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "externalHostAccessError",
        "event": "invalid external host checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid external host checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid external host checksum error"
    }
