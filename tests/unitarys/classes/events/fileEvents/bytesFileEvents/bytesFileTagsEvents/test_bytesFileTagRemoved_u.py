"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileTagRemoved
    target = BytesFileTarget()
    mothers = (FileTagRemoved, BytesFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "bytesFileTagsEvent",
        "event": "bytes file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file tag removed event",
        "classDescription": "class contained all basic information/functinality of a bytes file tag removed event"
    }
