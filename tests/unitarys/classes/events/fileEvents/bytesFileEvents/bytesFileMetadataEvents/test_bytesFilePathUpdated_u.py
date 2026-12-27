"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFilePathUpdated
    target = BytesFileTarget()
    mothers = (FilePathUpdated, BytesFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "bytesFileMetadataEvent",
        "event": "bytes file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file path updated event",
        "classDescription": "class contained all basic information/functinality of a bytes file path updated event"
    }
