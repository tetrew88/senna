"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileRequiredKeysUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileRequiredKeysUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileRequiredKeysUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileRequiredKeysUpdated
    target = BytesConfigFileTarget()
    mothers = (ConfigFileRequiredKeysUpdated, BytesConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "configRequiredKeys",
        "eventType": "bytesConfigFileMetadataEvent",
        "event": "bytes config file required keys updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file required keys updated event",
        "classDescription": "class contained all basic information/functinality of a bytes config file required keys updated event"
    }
