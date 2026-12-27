"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.invalidServerClientChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidServerClientChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidServerClientChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidServerClientChecksum
    target = ServerClientTarget()
    mothers = (ServerClientAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "serverClientAccessError",
        "event": "invalid server client checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid server client checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid server client checksum error"
    }
