"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileTagRemoved
    target = FileTarget()
    mothers = (FileTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "fileTagsEvent",
        "event": "file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file tag removed event",
        "classDescription": "class contained all basic information/functinality of a file tag removed event"
    }
