"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileTagsEvent
    target = ConfigFileTarget()
    mothers = (FileTagsEvent, ConfigFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "configFileTagsEvent",
        "event": "config file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file tags event",
        "classDescription": "class contained all basic information/functinality of a config file tags event"
    }
