"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFolderRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFolderRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFolderRealPath
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "failed get folder real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get folder real path error",
        "classDescription": "class contained all basic information/functinality of a failed get folder real path error"
    }
