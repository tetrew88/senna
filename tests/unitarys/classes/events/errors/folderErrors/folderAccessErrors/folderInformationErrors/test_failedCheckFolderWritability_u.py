"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFolderWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFolderWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFolderWritability
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "folderInformationError",
        "event": "failed check folder writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check folder writability error",
        "classDescription": "class contained all basic information/functinality of a failed check folder writability error"
    }
