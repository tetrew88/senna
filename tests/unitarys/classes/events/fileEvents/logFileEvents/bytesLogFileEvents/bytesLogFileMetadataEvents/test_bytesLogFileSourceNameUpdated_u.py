"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileSourceNameUpdated
    target = BytesLogFileTarget()
    mothers = (BytesFileSourceNameUpdated, LogFileSourceNameUpdated, BytesLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "bytesLogFileMetadataEvent",
        "event": "bytes log file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file source name updated event",
        "classDescription": "class contained all basic information/functinality of a bytes log file source name updated event"
    }
