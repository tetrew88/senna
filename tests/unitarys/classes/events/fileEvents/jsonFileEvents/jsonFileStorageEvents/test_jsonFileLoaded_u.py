"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileLoaded
    target = JsonFileTarget()
    mothers = (FileLoaded, JsonFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "jsonFileStorageEvent",
        "event": "json file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file loaded event",
        "classDescription": "class contained all basic information/functinality of a json file loaded event"
    }
