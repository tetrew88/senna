"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileDescriptionUpdated
    target = FileTarget()
    mothers = (FileMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "fileMetadataEvent",
        "event": "file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file description updated event",
        "classDescription": "class contained all basic information/functinality of a file description updated event"
    }
