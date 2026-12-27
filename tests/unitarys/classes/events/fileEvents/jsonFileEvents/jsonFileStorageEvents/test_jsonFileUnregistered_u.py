"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileUnregistered
    target = JsonFileTarget()
    mothers = (FileUnregistered, JsonFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "jsonFileStorageEvent",
        "event": "json file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file unregistered event",
        "classDescription": "class contained all basic information/functinality of a json file unregistered event"
    }
