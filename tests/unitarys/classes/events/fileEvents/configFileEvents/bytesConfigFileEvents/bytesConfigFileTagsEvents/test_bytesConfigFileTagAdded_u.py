"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileTagAdded
    target = BytesConfigFileTarget()
    mothers = (BytesFileTagAdded, ConfigFileTagAdded, BytesConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "bytesConfigFileTagsEvent",
        "event": "bytes config file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file tag added event",
        "classDescription": "class contained all basic information/functinality of a bytes config file tag added event"
    }
