"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileTagAdded
    target = FileTarget()
    mothers = (FileTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "fileTagsEvent",
        "event": "file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file tag added event",
        "classDescription": "class contained all basic information/functinality of a file tag added event"
    }
