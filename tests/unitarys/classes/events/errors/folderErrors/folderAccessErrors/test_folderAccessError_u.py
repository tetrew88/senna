"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderAccessError
    target = FolderTarget()
    mothers = (ClassAccessError, FolderError)
    defaultValues = {
        "accessorName": "",
        "accessType": "list",
        "eventType": "folderAccessError",
        "event": "folder access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of folder access error",
        "classDescription": "class contained all basic information/functinality of all folder access error of the core"
    }
