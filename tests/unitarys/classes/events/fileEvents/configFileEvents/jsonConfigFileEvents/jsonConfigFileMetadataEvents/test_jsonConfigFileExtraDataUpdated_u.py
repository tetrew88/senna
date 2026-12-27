"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileExtraDataUpdated
    target = JsonConfigFileTarget()
    mothers = (JsonFileExtraDataUpdated, ConfigFileExtraDataUpdated, JsonConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "jsonConfigFileMetadataEvent",
        "event": "json config file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file extra data updated event",
        "classDescription": "class contained all basic information/functinality of a json config file extra data updated event"
    }
