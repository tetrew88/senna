"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileModificationDenied
    target = FileTarget()
    mothers = (FileStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "fileStateEvent",
        "event": "file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of file modification denied event",
        "classDescription": "class contained all basic information/functinality of a file modification denied event"
    }
