"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileAccessEvent
    target = FileTarget()
    mothers = (ClassAccessEvent, FileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "fileAccessEvent",
        "event": "file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file access event",
        "classDescription": "class contained all basic information/functinality of a file access event"
    }
