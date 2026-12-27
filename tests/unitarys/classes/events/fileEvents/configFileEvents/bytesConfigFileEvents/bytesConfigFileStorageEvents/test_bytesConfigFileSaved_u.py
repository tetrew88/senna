"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileSaved
    target = BytesConfigFileTarget()
    mothers = (BytesFileSaved, ConfigFileSaved, BytesConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "bytesConfigFileStorageEvent",
        "event": "bytes config file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file saved event",
        "classDescription": "class contained all basic information/functinality of a bytes config file saved event"
    }
