"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileRequiredKeysUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileRequiredKeysUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileRequiredKeysUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileRequiredKeysUpdated
    target = ConfigFileTarget()
    mothers = (ConfigFileMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "configRequiredKeys",
        "eventType": "configFileMetadataEvent",
        "event": "config file required keys updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file required keys updated event",
        "classDescription": "class contained all basic information/functinality of a config file required keys updated event"
    }
