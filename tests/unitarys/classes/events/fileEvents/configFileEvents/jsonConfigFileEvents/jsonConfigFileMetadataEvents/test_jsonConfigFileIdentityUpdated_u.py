"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileIdentityUpdated
    target = JsonConfigFileTarget()
    mothers = (JsonFileIdentityUpdated, ConfigFileIdentityUpdated, JsonConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "jsonConfigFileMetadataEvent",
        "event": "json config file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file identity updated event",
        "classDescription": "class contained all basic information/functinality of a json config file identity updated event"
    }
