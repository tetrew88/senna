"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileIdentityUpdated
    target = BytesConfigFileTarget()
    mothers = (BytesFileIdentityUpdated, ConfigFileIdentityUpdated, BytesConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "bytesConfigFileMetadataEvent",
        "event": "bytes config file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file identity updated event",
        "classDescription": "class contained all basic information/functinality of a bytes config file identity updated event"
    }
