"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFilePathUpdated
    target = JsonConfigFileTarget()
    mothers = (JsonFilePathUpdated, ConfigFilePathUpdated, JsonConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "jsonConfigFileMetadataEvent",
        "event": "json config file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file path updated event",
        "classDescription": "class contained all basic information/functinality of a json config file path updated event"
    }
