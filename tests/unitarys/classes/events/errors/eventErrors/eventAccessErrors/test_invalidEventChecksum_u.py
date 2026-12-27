"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.invalidEventChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidEventChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidEventChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidEventChecksum
    target = EventTarget()
    mothers = (EventAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "eventAccessError",
        "event": "invalid event checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid event checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid event checksum error"
    }
