"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.invalidInterfaceChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidInterfaceChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidInterfaceChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidInterfaceChecksum
    target = InterfaceTarget()
    mothers = (InterfaceAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "interfaceAccessError",
        "event": "invalid interface checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid interface checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid interface checksum error"
    }
