"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileTagAdded
    target = BytesFileTarget()
    mothers = (FileTagAdded, BytesFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "bytesFileTagsEvent",
        "event": "bytes file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file tag added event",
        "classDescription": "class contained all basic information/functinality of a bytes file tag added event"
    }
