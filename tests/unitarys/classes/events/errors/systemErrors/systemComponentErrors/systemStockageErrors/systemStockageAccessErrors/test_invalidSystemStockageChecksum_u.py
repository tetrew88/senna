"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.invalidSystemStockageChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidSystemStockageChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidSystemStockageChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidSystemStockageChecksum
    target = SystemStockageTarget()
    mothers = (InvalidSystemComponentChecksum, InvalidFolderChecksum, SystemStockageAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemStockageAccessError",
        "event": "invalid system stockage checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid system stockage checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid system stockage checksum error"
    }
