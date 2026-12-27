"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileTagsUpdated
    target = BytesLogFileTarget()
    mothers = (BytesFileTagsUpdated, LogFileTagsUpdated, BytesLogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "bytesLogFileTagsEvent",
        "event": "bytes log file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file tags updated event",
        "classDescription": "class contained all basic information/functinality of a bytes log file tags updated event"
    }
