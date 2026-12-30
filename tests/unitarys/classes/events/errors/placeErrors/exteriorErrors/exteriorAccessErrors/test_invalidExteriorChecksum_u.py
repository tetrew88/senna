"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.invalidExteriorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidExteriorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidExteriorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidExteriorChecksum
    target = ExteriorTarget()
    mothers = (InvalidPlaceChecksum, ExteriorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "exteriorAccessError",
        "event": "invalid exterior checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid exterior checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid exterior checksum error"
    }