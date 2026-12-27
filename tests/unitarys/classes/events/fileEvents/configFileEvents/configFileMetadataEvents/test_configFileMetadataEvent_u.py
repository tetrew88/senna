"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileMetadataEvent
    target = ConfigFileTarget()
    mothers = (FileMetadataEvent, ConfigFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "configFileMetadataEvent",
        "event": "config file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file metadata event",
        "classDescription": "class contained all basic information/functinality of a config file metadata event"
    }
