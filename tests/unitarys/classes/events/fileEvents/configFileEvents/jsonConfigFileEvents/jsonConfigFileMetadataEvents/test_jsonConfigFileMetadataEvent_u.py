"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileMetadataEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileMetadataEvent, ConfigFileMetadataEvent, JsonConfigFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "jsonConfigFileMetadataEvent",
        "event": "json config file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file metadata event",
        "classDescription": "class contained all basic information/functinality of a json config file metadata event"
    }
