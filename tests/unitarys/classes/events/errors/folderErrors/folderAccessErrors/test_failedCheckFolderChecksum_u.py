"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedCheckFolderChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFolderChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFolderChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFolderChecksum
    target = FolderTarget()
    mothers = (FolderAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "folderAccessError",
        "event": "failed check folder checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check folder checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check folder checksum error"
    }
