"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileIdentityUpdated
    target = ConfigFileTarget()
    mothers = (FileIdentityUpdated, ConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "configFileMetadataEvent",
        "event": "config file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file identity updated event",
        "classDescription": "class contained all basic information/functinality of a config file identity updated event"
    }
