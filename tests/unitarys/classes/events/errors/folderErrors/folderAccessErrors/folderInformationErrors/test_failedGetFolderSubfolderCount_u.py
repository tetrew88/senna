"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderSubfolderCount import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFolderSubfolderCount_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFolderSubfolderCount

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFolderSubfolderCount
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "failed get folder subfolder count",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get folder subfolder count error",
        "classDescription": "class contained all basic information/functinality of a failed get folder subfolder count error"
    }
