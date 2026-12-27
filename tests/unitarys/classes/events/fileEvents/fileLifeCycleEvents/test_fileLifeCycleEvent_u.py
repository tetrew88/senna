"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileLifeCycleEvent
    target = FileTarget()
    mothers = (ClassLifeCycleEvent, FileEvent)
    defaultValues = {
        "eventType": "fileLifeCycleEvent",
        "event": "file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file life cycle event",
        "classDescription": "class contained all basic information/functinality of a file life cycle event"
    }
