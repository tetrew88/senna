"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileChecksumComputed
    target = JsonLogFileTarget()
    mothers = (JsonFileChecksumComputed, LogFileChecksumComputed, JsonLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "jsonLogFileAccessEvent",
        "event": "json log file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file checksum computed event",
        "classDescription": "class contained all basic information/functinality of a json log file checksum computed event"
    }
