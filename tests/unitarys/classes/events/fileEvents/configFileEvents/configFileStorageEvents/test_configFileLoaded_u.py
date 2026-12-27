"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileLoaded
    target = ConfigFileTarget()
    mothers = (FileLoaded, ConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "configFileStorageEvent",
        "event": "config file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file loaded event",
        "classDescription": "class contained all basic information/functinality of a config file loaded event"
    }
