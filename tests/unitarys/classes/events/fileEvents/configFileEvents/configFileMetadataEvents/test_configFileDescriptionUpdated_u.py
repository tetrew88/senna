"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileDescriptionUpdated
    target = ConfigFileTarget()
    mothers = (FileDescriptionUpdated, ConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "configFileMetadataEvent",
        "event": "config file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file description updated event",
        "classDescription": "class contained all basic information/functinality of a config file description updated event"
    }
