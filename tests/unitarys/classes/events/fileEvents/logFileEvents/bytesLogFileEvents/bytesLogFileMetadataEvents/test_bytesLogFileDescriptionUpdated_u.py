"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileDescriptionUpdated
    target = BytesLogFileTarget()
    mothers = (BytesFileDescriptionUpdated, LogFileDescriptionUpdated, BytesLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "bytesLogFileMetadataEvent",
        "event": "bytes log file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file description updated event",
        "classDescription": "class contained all basic information/functinality of a bytes log file description updated event"
    }
