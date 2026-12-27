"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFolderReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFolderReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFolderReadability
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "folderInformationError",
        "event": "failed check folder readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check folder readability error",
        "classDescription": "class contained all basic information/functinality of a failed check folder readability error"
    }
