"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_fileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the FileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = FileCloned
    target = FileTarget()
    mothers = (FileLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "fileLifeCycleEvent",
        "event": "file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file cloned event",
        "classDescription": "class contained all basic information/functinality of a file cloned event"
    }
