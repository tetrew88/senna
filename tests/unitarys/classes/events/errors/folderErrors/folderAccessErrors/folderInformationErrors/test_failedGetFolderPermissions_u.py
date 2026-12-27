"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderPermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFolderPermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFolderPermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFolderPermissions
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "failed get folder permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get folder permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get folder permissions error"
    }
