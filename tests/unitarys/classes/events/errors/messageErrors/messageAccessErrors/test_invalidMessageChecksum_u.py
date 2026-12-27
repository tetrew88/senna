"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.invalidMessageChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidMessageChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidMessageChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidMessageChecksum
    target = MessageTarget()
    mothers = (MessageAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "messageAccessError",
        "event": "invalid message checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid message checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid message checksum error"
    }
