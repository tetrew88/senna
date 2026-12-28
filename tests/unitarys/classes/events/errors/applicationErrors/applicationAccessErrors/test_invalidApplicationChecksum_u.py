"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.invalidApplicationChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidApplicationChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidApplicationChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidApplicationChecksum
    target = ApplicationTarget()
    mothers = (ApplicationAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "applicationAccessError",
        "event": "invalid application checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid application checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid application checksum error"
    }
