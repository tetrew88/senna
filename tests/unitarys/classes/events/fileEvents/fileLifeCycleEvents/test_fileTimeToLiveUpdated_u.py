"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileTimeToLiveUpdated
    target = FileTarget()
    mothers = (FileLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "fileLifeCycleEvent",
        "event": "file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file time to live updated event",
        "classDescription": "class contained all basic information/functinality of a file time to live updated event"
    }
