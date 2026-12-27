"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileSourceNameUpdated
    target = JsonFileTarget()
    mothers = (FileSourceNameUpdated, JsonFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "jsonFileMetadataEvent",
        "event": "json file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file source name updated event",
        "classDescription": "class contained all basic information/functinality of a json file source name updated event"
    }
