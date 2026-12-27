"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.invalidJsonLogFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidJsonLogFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidJsonLogFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidJsonLogFileChecksum
    target = JsonLogFileTarget()
    mothers = (InvalidJsonFileChecksum, InvalidLogFileChecksum, JsonLogFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "jsonLogFileAccessError",
        "event": "invalid json log file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid json log file checksum error",
        "classDescription": "class contained all basic information/functinality of a invalid json log file checksum error"
    }
