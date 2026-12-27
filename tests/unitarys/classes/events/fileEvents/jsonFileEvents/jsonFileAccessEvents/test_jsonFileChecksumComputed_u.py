"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileChecksumComputed
    target = JsonFileTarget()
    mothers = (FileChecksumComputed, JsonFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "jsonFileAccessEvent",
        "event": "json file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file checksum computed event",
        "classDescription": "class contained all basic information/functinality of a json file checksum computed event"
    }
