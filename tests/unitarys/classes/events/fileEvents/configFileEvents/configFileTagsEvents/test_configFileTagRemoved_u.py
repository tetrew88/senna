"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileTagRemoved
    target = ConfigFileTarget()
    mothers = (FileTagRemoved, ConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "configFileTagsEvent",
        "event": "config file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file tag removed event",
        "classDescription": "class contained all basic information/functinality of a config file tag removed event"
    }
