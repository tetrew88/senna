"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileDescriptionUpdated
    target = BytesConfigFileTarget()
    mothers = (BytesFileDescriptionUpdated, ConfigFileDescriptionUpdated, BytesConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "bytesConfigFileMetadataEvent",
        "event": "bytes config file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file description updated event",
        "classDescription": "class contained all basic information/functinality of a bytes config file description updated event"
    }
