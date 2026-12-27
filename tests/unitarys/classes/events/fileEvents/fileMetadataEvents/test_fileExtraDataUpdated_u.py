"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileExtraDataUpdated
    target = FileTarget()
    mothers = (FileMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "fileMetadataEvent",
        "event": "file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file extra data updated event",
        "classDescription": "class contained all basic information/functinality of a file extra data updated event"
    }
