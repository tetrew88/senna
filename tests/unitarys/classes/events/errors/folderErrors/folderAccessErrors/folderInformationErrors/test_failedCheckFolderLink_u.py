"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderLink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFolderLink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFolderLink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFolderLink
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "folderInformationError",
        "event": "failed check folder link",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check folder link error",
        "classDescription": "class contained all basic information/functinality of a failed check folder link error"
    }
