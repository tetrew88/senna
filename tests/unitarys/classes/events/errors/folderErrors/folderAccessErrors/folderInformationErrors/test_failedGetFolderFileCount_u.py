"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderFileCount import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFolderFileCount_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFolderFileCount

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFolderFileCount
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "failed get folder file count",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get folder file count error",
        "classDescription": "class contained all basic information/functinality of a failed get folder file count error"
    }
