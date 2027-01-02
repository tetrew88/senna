"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.invalidChildModeChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidChildModeChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidChildModeChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidChildModeChecksum
    target = ChildModeTarget()
    mothers = (ChildModeAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "childModeAccessError",
        "event": "invalid child mode checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid child mode checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid child mode checksum error"
    }
