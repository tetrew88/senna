"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileChecksumComputed
    target = BytesConfigFileTarget()
    mothers = (BytesFileChecksumComputed, ConfigFileChecksumComputed, BytesConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "bytesConfigFileAccessEvent",
        "event": "bytes config file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file checksum computed event",
        "classDescription": "class contained all basic information/functinality of a bytes config file checksum computed event"
    }
