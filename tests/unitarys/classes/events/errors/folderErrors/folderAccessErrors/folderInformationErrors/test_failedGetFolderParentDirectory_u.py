"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderParentDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFolderParentDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFolderParentDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFolderParentDirectory
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "failed get folder parent directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get folder parent directory error",
        "classDescription": "class contained all basic information/functinality of a failed get folder parent directory error"
    }
