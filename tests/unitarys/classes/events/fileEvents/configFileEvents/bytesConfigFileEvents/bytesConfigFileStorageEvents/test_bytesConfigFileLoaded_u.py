"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileLoaded
    target = BytesConfigFileTarget()
    mothers = (BytesFileLoaded, ConfigFileLoaded, BytesConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "bytesConfigFileStorageEvent",
        "event": "bytes config file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file loaded event",
        "classDescription": "class contained all basic information/functinality of a bytes config file loaded event"
    }
