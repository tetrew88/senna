"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileTagRemoved
    target = BytesConfigFileTarget()
    mothers = (BytesFileTagRemoved, ConfigFileTagRemoved, BytesConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "bytesConfigFileTagsEvent",
        "event": "bytes config file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file tag removed event",
        "classDescription": "class contained all basic information/functinality of a bytes config file tag removed event"
    }
