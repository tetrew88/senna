"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_jsonLogFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = JsonLogFileChecksumVerified
    target = JsonLogFileTarget()
    mothers = (JsonFileChecksumVerified, LogFileChecksumVerified, JsonLogFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "jsonLogFileAccessEvent",
        "event": "json log file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file checksum verified event",
        "classDescription": "class contained all basic information/functinality of a json log file checksum verified event"
    }
