"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileExtraDataUpdated
    target = JsonFileTarget()
    mothers = (FileExtraDataUpdated, JsonFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "jsonFileMetadataEvent",
        "event": "json file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file extra data updated event",
        "classDescription": "class contained all basic information/functinality of a json file extra data updated event"
    }
