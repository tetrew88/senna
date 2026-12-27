"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileRead
    target = FileTarget()
    mothers = (FileAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "fileAccessEvent",
        "event": "file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file read event",
        "classDescription": "class contained all basic information/functinality of a file read event"
    }
