"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFilePathUpdated
    target = ConfigFileTarget()
    mothers = (FilePathUpdated, ConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "configFileMetadataEvent",
        "event": "config file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file path updated event",
        "classDescription": "class contained all basic information/functinality of a config file path updated event"
    }
