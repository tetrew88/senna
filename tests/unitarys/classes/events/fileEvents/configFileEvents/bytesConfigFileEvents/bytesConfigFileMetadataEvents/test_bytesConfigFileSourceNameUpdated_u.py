"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileSourceNameUpdated
    target = BytesConfigFileTarget()
    mothers = (BytesFileSourceNameUpdated, ConfigFileSourceNameUpdated, BytesConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "bytesConfigFileMetadataEvent",
        "event": "bytes config file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file source name updated event",
        "classDescription": "class contained all basic information/functinality of a bytes config file source name updated event"
    }
