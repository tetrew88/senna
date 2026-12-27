"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileIdentityUpdated
    target = FileTarget()
    mothers = (FileMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "fileMetadataEvent",
        "event": "file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file identity updated event",
        "classDescription": "class contained all basic information/functinality of a file identity updated event"
    }
