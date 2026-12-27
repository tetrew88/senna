"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileInspected
    target = FileTarget()
    mothers = (FileAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "fileAccessEvent",
        "event": "file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file inspected event",
        "classDescription": "class contained all basic information/functinality of a file inspected event"
    }
