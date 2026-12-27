"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileChecksumComputed
    target = ConfigFileTarget()
    mothers = (FileChecksumComputed, ConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "configFileAccessEvent",
        "event": "config file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file checksum computed event",
        "classDescription": "class contained all basic information/functinality of a config file checksum computed event"
    }
