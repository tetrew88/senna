"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.invalidElementManagerChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidElementManagerChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidElementManagerChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidElementManagerChecksum
    target = ElementManagerTarget()
    mothers = (ElementManagerAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "elementManagerAccessError",
        "event": "invalid element manager checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid element manager checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid element manager checksum error"
    }