"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.invalidPersonAuthorizationChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidPersonAuthorizationChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidPersonAuthorizationChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidPersonAuthorizationChecksum
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personAuthorizationAccessError",
        "event": "invalid person authorization checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid person authorization checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid person authorization checksum error"
    }
