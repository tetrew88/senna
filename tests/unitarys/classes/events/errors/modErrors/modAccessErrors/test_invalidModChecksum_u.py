"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.invalidModChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidModChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidModChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidModChecksum
    target = ModTarget()
    mothers = (ModAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "modAccessError",
        "event": "invalid mod checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid mod checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid mod checksum error"
    }
