"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileSourceNameUpdated
    target = ConfigFileTarget()
    mothers = (FileSourceNameUpdated, ConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "configFileMetadataEvent",
        "event": "config file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file source name updated event",
        "classDescription": "class contained all basic information/functinality of a config file source name updated event"
    }
