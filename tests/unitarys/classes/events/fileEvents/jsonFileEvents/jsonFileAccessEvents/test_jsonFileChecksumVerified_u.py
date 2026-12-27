"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_jsonFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the JsonFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = JsonFileChecksumVerified
    target = JsonFileTarget()
    mothers = (FileChecksumVerified, JsonFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "jsonFileAccessEvent",
        "event": "json file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file checksum verified event",
        "classDescription": "class contained all basic information/functinality of a json file checksum verified event"
    }
