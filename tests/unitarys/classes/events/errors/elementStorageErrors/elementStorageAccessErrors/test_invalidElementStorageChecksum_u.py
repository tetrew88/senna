"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.invalidElementStorageChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidElementStorageChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidElementStorageChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidElementStorageChecksum
    target = ElementStorageTarget()
    mothers = (ElementStorageAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "elementStorageAccessError",
        "event": "invalid element storage checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid element storage checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid element storage checksum error"
    }