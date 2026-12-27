"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.filePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_filePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FilePathUpdated
    target = FileTarget()
    mothers = (FileMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "fileMetadataEvent",
        "event": "file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file path updated event",
        "classDescription": "class contained all basic information/functinality of a file path updated event"
    }
