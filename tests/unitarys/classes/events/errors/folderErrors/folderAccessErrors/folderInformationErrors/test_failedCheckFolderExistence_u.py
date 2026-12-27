"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFolderExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFolderExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFolderExistence
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "folderInformationError",
        "event": "failed check folder existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check folder existence error",
        "classDescription": "class contained all basic information/functinality of a failed check folder existence error"
    }
