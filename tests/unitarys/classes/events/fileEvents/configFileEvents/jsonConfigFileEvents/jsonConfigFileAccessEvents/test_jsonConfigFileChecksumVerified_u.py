"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_jsonConfigFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = JsonConfigFileChecksumVerified
    target = JsonConfigFileTarget()
    mothers = (JsonFileChecksumVerified, ConfigFileChecksumVerified, JsonConfigFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "jsonConfigFileAccessEvent",
        "event": "json config file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file checksum verified event",
        "classDescription": "class contained all basic information/functinality of a json config file checksum verified event"
    }
