"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileLoaded
    target = JsonConfigFileTarget()
    mothers = (JsonFileLoaded, ConfigFileLoaded, JsonConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "jsonConfigFileStorageEvent",
        "event": "json config file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file loaded event",
        "classDescription": "class contained all basic information/functinality of a json config file loaded event"
    }
