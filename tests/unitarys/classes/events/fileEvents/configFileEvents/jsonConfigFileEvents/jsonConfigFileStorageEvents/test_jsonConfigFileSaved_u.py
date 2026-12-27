"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileSaved
    target = JsonConfigFileTarget()
    mothers = (JsonFileSaved, ConfigFileSaved, JsonConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "jsonConfigFileStorageEvent",
        "event": "json config file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file saved event",
        "classDescription": "class contained all basic information/functinality of a json config file saved event"
    }
