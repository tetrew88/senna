"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.invalidFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidFileChecksum
    target = FileTarget()
    mothers = (FileAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "fileAccessError",
        "event": "invalid file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid file checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid file checksum error"
    }
