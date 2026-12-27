"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.invalidFolderChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidFolderChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidFolderChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidFolderChecksum
    target = FolderTarget()
    mothers = (FolderAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "folderAccessError",
        "event": "invalid folder checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid folder checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid folder checksum error"
    }
