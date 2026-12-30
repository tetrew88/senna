"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.failedCheckProtocolDeviceChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProtocolDeviceChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProtocolDeviceChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProtocolDeviceChecksum
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "protocolDeviceAccessError",
        "event": "failed check protocol device checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check protocol device checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check protocol device checksum error"
    }