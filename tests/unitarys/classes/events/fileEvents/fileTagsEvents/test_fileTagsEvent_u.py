"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileTagsEvent
    target = FileTarget()
    mothers = (ClassTagsEvent, FileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "fileTagsEvent",
        "event": "file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file tags event",
        "classDescription": "class contained all basic information/functinality of a file tags event"
    }
