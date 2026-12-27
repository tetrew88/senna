"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileSaved
    target = ConfigFileTarget()
    mothers = (FileSaved, ConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "configFileStorageEvent",
        "event": "config file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file saved event",
        "classDescription": "class contained all basic information/functinality of a config file saved event"
    }
