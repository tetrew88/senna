"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFolderName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFolderName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFolderName
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "failed get folder name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get folder name error",
        "classDescription": "class contained all basic information/functinality of a failed get folder name error"
    }
