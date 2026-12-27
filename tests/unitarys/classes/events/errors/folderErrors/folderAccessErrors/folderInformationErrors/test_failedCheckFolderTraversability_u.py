"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderTraversability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFolderTraversability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFolderTraversability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFolderTraversability
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "folderInformationError",
        "event": "failed check folder traversability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check folder traversability error",
        "classDescription": "class contained all basic information/functinality of a failed check folder traversability error"
    }
