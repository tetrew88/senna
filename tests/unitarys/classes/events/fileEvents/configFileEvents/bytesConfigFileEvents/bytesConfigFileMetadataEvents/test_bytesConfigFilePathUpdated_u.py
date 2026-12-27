"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFilePathUpdated
    target = BytesConfigFileTarget()
    mothers = (BytesFilePathUpdated, ConfigFilePathUpdated, BytesConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "bytesConfigFileMetadataEvent",
        "event": "bytes config file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file path updated event",
        "classDescription": "class contained all basic information/functinality of a bytes config file path updated event"
    }
