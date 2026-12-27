"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileExtraDataUpdated
    target = BytesConfigFileTarget()
    mothers = (BytesFileExtraDataUpdated, ConfigFileExtraDataUpdated, BytesConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "bytesConfigFileMetadataEvent",
        "event": "bytes config file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file extra data updated event",
        "classDescription": "class contained all basic information/functinality of a bytes config file extra data updated event"
    }
