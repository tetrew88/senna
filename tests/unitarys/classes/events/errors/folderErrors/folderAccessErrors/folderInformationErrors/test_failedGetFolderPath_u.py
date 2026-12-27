"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFolderPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFolderPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFolderPath
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "failed get folder path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get folder path error",
        "classDescription": "class contained all basic information/functinality of a failed get folder path error"
    }
