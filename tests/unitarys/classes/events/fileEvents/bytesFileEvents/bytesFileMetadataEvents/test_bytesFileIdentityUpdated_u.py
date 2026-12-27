"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileIdentityUpdated
    target = BytesFileTarget()
    mothers = (FileIdentityUpdated, BytesFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "bytesFileMetadataEvent",
        "event": "bytes file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file identity updated event",
        "classDescription": "class contained all basic information/functinality of a bytes file identity updated event"
    }
