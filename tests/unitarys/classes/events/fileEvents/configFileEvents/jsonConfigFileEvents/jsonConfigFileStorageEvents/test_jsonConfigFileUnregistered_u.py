"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileUnregistered
    target = JsonConfigFileTarget()
    mothers = (JsonFileUnregistered, ConfigFileUnregistered, JsonConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "jsonConfigFileStorageEvent",
        "event": "json config file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file unregistered event",
        "classDescription": "class contained all basic information/functinality of a json config file unregistered event"
    }
