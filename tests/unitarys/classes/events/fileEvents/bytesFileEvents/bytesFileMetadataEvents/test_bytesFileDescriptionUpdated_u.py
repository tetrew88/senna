"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileDescriptionUpdated
    target = BytesFileTarget()
    mothers = (FileDescriptionUpdated, BytesFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "bytesFileMetadataEvent",
        "event": "bytes file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file description updated event",
        "classDescription": "class contained all basic information/functinality of a bytes file description updated event"
    }
