"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileRequiredKeysUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileRequiredKeysUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileRequiredKeysUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileRequiredKeysUpdated
    target = JsonConfigFileTarget()
    mothers = (ConfigFileRequiredKeysUpdated, JsonConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "configRequiredKeys",
        "eventType": "jsonConfigFileMetadataEvent",
        "event": "json config file required keys updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file required keys updated event",
        "classDescription": "class contained all basic information/functinality of a json config file required keys updated event"
    }
