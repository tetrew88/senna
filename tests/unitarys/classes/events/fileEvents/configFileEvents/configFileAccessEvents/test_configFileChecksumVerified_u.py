"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_configFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ConfigFileChecksumVerified
    target = ConfigFileTarget()
    mothers = (FileChecksumVerified, ConfigFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "configFileAccessEvent",
        "event": "config file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file checksum verified event",
        "classDescription": "class contained all basic information/functinality of a config file checksum verified event"
    }
