"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileTagsUpdated
    target = ConfigFileTarget()
    mothers = (FileTagsUpdated, ConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "configFileTagsEvent",
        "event": "config file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file tags updated event",
        "classDescription": "class contained all basic information/functinality of a config file tags updated event"
    }
