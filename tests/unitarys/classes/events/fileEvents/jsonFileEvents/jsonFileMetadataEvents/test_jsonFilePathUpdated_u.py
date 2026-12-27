"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFilePathUpdated
    target = JsonFileTarget()
    mothers = (FilePathUpdated, JsonFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "jsonFileMetadataEvent",
        "event": "json file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file path updated event",
        "classDescription": "class contained all basic information/functinality of a json file path updated event"
    }
