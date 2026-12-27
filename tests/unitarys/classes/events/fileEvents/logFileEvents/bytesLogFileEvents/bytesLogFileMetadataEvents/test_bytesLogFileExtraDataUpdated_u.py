"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileExtraDataUpdated
    target = BytesLogFileTarget()
    mothers = (BytesFileExtraDataUpdated, LogFileExtraDataUpdated, BytesLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "bytesLogFileMetadataEvent",
        "event": "bytes log file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file extra data updated event",
        "classDescription": "class contained all basic information/functinality of a bytes log file extra data updated event"
    }
