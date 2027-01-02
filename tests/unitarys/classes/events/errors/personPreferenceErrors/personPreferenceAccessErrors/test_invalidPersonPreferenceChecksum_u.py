"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.invalidPersonPreferenceChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidPersonPreferenceChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidPersonPreferenceChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidPersonPreferenceChecksum
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personPreferenceAccessError",
        "event": "invalid person preference checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid person preference checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid person preference checksum error"
    }
