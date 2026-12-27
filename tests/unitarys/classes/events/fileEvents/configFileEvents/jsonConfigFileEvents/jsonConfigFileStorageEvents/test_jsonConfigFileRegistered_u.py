"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileRegistered
    target = JsonConfigFileTarget()
    mothers = (JsonFileRegistered, ConfigFileRegistered, JsonConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "jsonConfigFileStorageEvent",
        "event": "json config file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file registered event",
        "classDescription": "class contained all basic information/functinality of a json config file registered event"
    }
