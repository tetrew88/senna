"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileStorageEvent
    target = ConfigFileTarget()
    mothers = (FileStorageEvent, ConfigFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "configFileStorageEvent",
        "event": "config file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file storage event",
        "classDescription": "class contained all basic information/functinality of a config file storage event"
    }
