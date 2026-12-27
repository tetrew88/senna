"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileStorageEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileStorageEvent, ConfigFileStorageEvent, JsonConfigFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "jsonConfigFileStorageEvent",
        "event": "json config file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file storage event",
        "classDescription": "class contained all basic information/functinality of a json config file storage event"
    }
