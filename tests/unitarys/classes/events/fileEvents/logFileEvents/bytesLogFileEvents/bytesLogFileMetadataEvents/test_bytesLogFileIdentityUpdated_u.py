"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileIdentityUpdated
    target = BytesLogFileTarget()
    mothers = (BytesFileIdentityUpdated, LogFileIdentityUpdated, BytesLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "bytesLogFileMetadataEvent",
        "event": "bytes log file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file identity updated event",
        "classDescription": "class contained all basic information/functinality of a bytes log file identity updated event"
    }
