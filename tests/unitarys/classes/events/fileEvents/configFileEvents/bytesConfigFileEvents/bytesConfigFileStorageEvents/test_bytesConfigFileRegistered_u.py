"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileRegistered
    target = BytesConfigFileTarget()
    mothers = (BytesFileRegistered, ConfigFileRegistered, BytesConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "bytesConfigFileStorageEvent",
        "event": "bytes config file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file registered event",
        "classDescription": "class contained all basic information/functinality of a bytes config file registered event"
    }
