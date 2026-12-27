"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderAccessDenied
    target = FolderTarget()
    mothers = (FolderAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "list",
        "eventType": "folderAccessError",
        "event": "folder access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of folder access denied error",
        "classDescription": "class contained all basic information/functinality of a folder access denied error"
    }
