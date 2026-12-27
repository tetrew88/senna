"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.invalidToolChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidToolChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidToolChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidToolChecksum
    target = ToolTarget()
    mothers = (ToolAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "toolAccessError",
        "event": "invalid tool checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid tool checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid tool checksum error"
    }
