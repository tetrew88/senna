"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileStorageEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileStorageEvent, ConfigFileStorageEvent, BytesConfigFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "bytesConfigFileStorageEvent",
        "event": "bytes config file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file storage event",
        "classDescription": "class contained all basic information/functinality of a bytes config file storage event"
    }
