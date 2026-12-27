"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileTagsEvent
    target = BytesFileTarget()
    mothers = (FileTagsEvent, BytesFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "bytesFileTagsEvent",
        "event": "bytes file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file tags event",
        "classDescription": "class contained all basic information/functinality of a bytes file tags event"
    }
