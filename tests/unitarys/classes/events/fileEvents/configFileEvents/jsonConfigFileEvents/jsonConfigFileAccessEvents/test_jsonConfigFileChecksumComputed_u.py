"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileChecksumComputed
    target = JsonConfigFileTarget()
    mothers = (JsonFileChecksumComputed, ConfigFileChecksumComputed, JsonConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "jsonConfigFileAccessEvent",
        "event": "json config file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file checksum computed event",
        "classDescription": "class contained all basic information/functinality of a json config file checksum computed event"
    }
