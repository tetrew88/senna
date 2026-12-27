"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_folderChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the FolderChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = FolderChecksumVerified
    target = FolderTarget()
    mothers = (FolderAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "folderAccessEvent",
        "event": "folder checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder checksum verified event",
        "classDescription": "class contained all basic information/functinality of a folder checksum verified event"
    }
