"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileTimeToLiveResetted
    target = FileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (FileTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "fileLifeCycleEvent",
        "event": "file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a file time to live resetted event"
    }
