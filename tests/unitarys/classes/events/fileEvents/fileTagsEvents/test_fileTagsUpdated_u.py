"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileTagsUpdated
    target = FileTarget()
    mothers = (FileTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "fileTagsEvent",
        "event": "file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file tags updated event",
        "classDescription": "class contained all basic information/functinality of a file tags updated event"
    }
