"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileExtraDataUpdated
    target = ConfigFileTarget()
    mothers = (FileExtraDataUpdated, ConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "configFileMetadataEvent",
        "event": "config file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file extra data updated event",
        "classDescription": "class contained all basic information/functinality of a config file extra data updated event"
    }
