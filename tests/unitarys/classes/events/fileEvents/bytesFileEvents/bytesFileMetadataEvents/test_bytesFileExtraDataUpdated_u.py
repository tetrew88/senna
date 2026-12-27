"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileExtraDataUpdated
    target = BytesFileTarget()
    mothers = (FileExtraDataUpdated, BytesFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "bytesFileMetadataEvent",
        "event": "bytes file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file extra data updated event",
        "classDescription": "class contained all basic information/functinality of a bytes file extra data updated event"
    }
