"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFolderSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFolderSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFolderSize
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "failed get folder size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get folder size error",
        "classDescription": "class contained all basic information/functinality of a failed get folder size error"
    }
