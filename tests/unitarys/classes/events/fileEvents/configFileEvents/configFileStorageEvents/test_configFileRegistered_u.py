"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileRegistered
    target = ConfigFileTarget()
    mothers = (FileRegistered, ConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "configFileStorageEvent",
        "event": "config file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file registered event",
        "classDescription": "class contained all basic information/functinality of a config file registered event"
    }
