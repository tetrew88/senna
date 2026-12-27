"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.invalidProcessChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidProcessChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidProcessChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidProcessChecksum
    target = ProcessTarget()
    mothers = (ProcessAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "processAccessError",
        "event": "invalid process checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid process checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid process checksum error"
    }
