"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.invalidExternalProcessChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidExternalProcessChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidExternalProcessChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidExternalProcessChecksum
    target = ExternalProcessTarget()
    mothers = (InvalidProcessChecksum, ExternalProcessAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "externalProcessAccessError",
        "event": "invalid external process checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid external process checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid external process checksum error"
    }
