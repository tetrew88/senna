"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileSourceNameUpdated
    target = BytesFileTarget()
    mothers = (FileSourceNameUpdated, BytesFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "bytesFileMetadataEvent",
        "event": "bytes file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file source name updated event",
        "classDescription": "class contained all basic information/functinality of a bytes file source name updated event"
    }
