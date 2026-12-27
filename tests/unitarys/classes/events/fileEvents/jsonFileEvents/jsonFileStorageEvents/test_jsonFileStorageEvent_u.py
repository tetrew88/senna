"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileStorageEvent
    target = JsonFileTarget()
    mothers = (FileStorageEvent, JsonFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "jsonFileStorageEvent",
        "event": "json file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file storage event",
        "classDescription": "class contained all basic information/functinality of a json file storage event"
    }
