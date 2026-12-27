"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileUnregistered
    target = BytesConfigFileTarget()
    mothers = (BytesFileUnregistered, ConfigFileUnregistered, BytesConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "bytesConfigFileStorageEvent",
        "event": "bytes config file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file unregistered event",
        "classDescription": "class contained all basic information/functinality of a bytes config file unregistered event"
    }
