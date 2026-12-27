"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileExpired
    target = FileTarget()
    mothers = (FileLifeCycleEvent,)
    defaultValues = {
        "eventType": "fileLifeCycleEvent",
        "event": "file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file expired event",
        "classDescription": "class contained all basic information/functinality of a file expired event"
    }
