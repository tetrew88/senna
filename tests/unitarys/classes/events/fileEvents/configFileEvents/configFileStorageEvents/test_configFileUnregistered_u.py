"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileUnregistered
    target = ConfigFileTarget()
    mothers = (FileUnregistered, ConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "configFileStorageEvent",
        "event": "config file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file unregistered event",
        "classDescription": "class contained all basic information/functinality of a config file unregistered event"
    }
