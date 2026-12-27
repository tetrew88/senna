"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderEmptiness import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFolderEmptiness_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFolderEmptiness

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFolderEmptiness
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "folderInformationError",
        "event": "failed check folder emptiness",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check folder emptiness error",
        "classDescription": "class contained all basic information/functinality of a failed check folder emptiness error"
    }
