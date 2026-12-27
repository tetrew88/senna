"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileTagAdded
    target = BytesLogFileTarget()
    mothers = (BytesFileTagAdded, LogFileTagAdded, BytesLogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "bytesLogFileTagsEvent",
        "event": "bytes log file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file tag added event",
        "classDescription": "class contained all basic information/functinality of a bytes log file tag added event"
    }
