"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileTagsEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileTagsEvent, ConfigFileTagsEvent, BytesConfigFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "bytesConfigFileTagsEvent",
        "event": "bytes config file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file tags event",
        "classDescription": "class contained all basic information/functinality of a bytes config file tags event"
    }
