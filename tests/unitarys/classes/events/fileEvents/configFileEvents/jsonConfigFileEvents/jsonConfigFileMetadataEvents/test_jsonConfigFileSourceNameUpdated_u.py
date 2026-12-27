"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileSourceNameUpdated
    target = JsonConfigFileTarget()
    mothers = (JsonFileSourceNameUpdated, ConfigFileSourceNameUpdated, JsonConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "jsonConfigFileMetadataEvent",
        "event": "json config file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file source name updated event",
        "classDescription": "class contained all basic information/functinality of a json config file source name updated event"
    }
