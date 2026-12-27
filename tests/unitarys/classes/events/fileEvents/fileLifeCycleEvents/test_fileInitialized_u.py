"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileInitialized
    target = FileTarget()
    mothers = (FileLifeCycleEvent,)
    defaultValues = {
        "eventType": "fileLifeCycleEvent",
        "event": "file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file initialized event",
        "classDescription": "class contained all basic information/functinality of a file initialized event"
    }
