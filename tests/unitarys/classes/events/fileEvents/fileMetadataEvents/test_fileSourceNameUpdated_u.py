"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileSourceNameUpdated
    target = FileTarget()
    mothers = (FileMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "fileMetadataEvent",
        "event": "file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file source name updated event",
        "classDescription": "class contained all basic information/functinality of a file source name updated event"
    }
