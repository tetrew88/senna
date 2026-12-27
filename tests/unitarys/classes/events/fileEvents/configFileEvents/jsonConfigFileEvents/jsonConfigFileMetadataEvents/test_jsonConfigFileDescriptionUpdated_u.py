"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileDescriptionUpdated
    target = JsonConfigFileTarget()
    mothers = (JsonFileDescriptionUpdated, ConfigFileDescriptionUpdated, JsonConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "jsonConfigFileMetadataEvent",
        "event": "json config file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file description updated event",
        "classDescription": "class contained all basic information/functinality of a json config file description updated event"
    }
