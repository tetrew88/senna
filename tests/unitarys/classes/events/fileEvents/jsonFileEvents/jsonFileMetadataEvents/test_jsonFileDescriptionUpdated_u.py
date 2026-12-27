"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileDescriptionUpdated
    target = JsonFileTarget()
    mothers = (FileDescriptionUpdated, JsonFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "jsonFileMetadataEvent",
        "event": "json file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file description updated event",
        "classDescription": "class contained all basic information/functinality of a json file description updated event"
    }
