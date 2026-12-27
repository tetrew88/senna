"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFilePathUpdated
    target = BytesLogFileTarget()
    mothers = (BytesFilePathUpdated, LogFilePathUpdated, BytesLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "bytesLogFileMetadataEvent",
        "event": "bytes log file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file path updated event",
        "classDescription": "class contained all basic information/functinality of a bytes log file path updated event"
    }
