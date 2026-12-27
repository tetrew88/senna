"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileIdentityUpdated
    target = JsonFileTarget()
    mothers = (FileIdentityUpdated, JsonFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "jsonFileMetadataEvent",
        "event": "json file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file identity updated event",
        "classDescription": "class contained all basic information/functinality of a json file identity updated event"
    }
