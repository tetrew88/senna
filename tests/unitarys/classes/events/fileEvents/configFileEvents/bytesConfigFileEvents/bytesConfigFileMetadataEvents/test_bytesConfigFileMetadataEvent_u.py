"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileMetadataEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileMetadataEvent, ConfigFileMetadataEvent, BytesConfigFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "bytesConfigFileMetadataEvent",
        "event": "bytes config file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file metadata event",
        "classDescription": "class contained all basic information/functinality of a bytes config file metadata event"
    }
