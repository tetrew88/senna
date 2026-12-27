"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_bytesConfigFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = BytesConfigFileChecksumVerified
    target = BytesConfigFileTarget()
    mothers = (BytesFileChecksumVerified, ConfigFileChecksumVerified, BytesConfigFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "bytesConfigFileAccessEvent",
        "event": "bytes config file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file checksum verified event",
        "classDescription": "class contained all basic information/functinality of a bytes config file checksum verified event"
    }
