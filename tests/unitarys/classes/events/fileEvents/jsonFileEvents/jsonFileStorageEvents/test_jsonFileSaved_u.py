"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileSaved
    target = JsonFileTarget()
    mothers = (FileSaved, JsonFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "jsonFileStorageEvent",
        "event": "json file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file saved event",
        "classDescription": "class contained all basic information/functinality of a json file saved event"
    }
