"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileTagsUpdated
    target = BytesConfigFileTarget()
    mothers = (BytesFileTagsUpdated, ConfigFileTagsUpdated, BytesConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "bytesConfigFileTagsEvent",
        "event": "bytes config file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file tags updated event",
        "classDescription": "class contained all basic information/functinality of a bytes config file tags updated event"
    }
