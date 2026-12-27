"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileRegistered
    target = JsonFileTarget()
    mothers = (FileRegistered, JsonFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "jsonFileStorageEvent",
        "event": "json file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file registered event",
        "classDescription": "class contained all basic information/functinality of a json file registered event"
    }
