"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.invalidSystemComponentChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidSystemComponentChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidSystemComponentChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidSystemComponentChecksum
    target = SystemComponentTarget()
    mothers = (SystemComponentAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemComponentAccessError",
        "event": "invalid system component checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid system component checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid system component checksum error"
    }
