"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileTagAdded
    target = ConfigFileTarget()
    mothers = (FileTagAdded, ConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "configFileTagsEvent",
        "event": "config file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file tag added event",
        "classDescription": "class contained all basic information/functinality of a config file tag added event"
    }
