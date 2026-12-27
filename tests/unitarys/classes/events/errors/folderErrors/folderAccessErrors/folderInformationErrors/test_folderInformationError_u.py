"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.folderInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderInformationError
    target = FolderTarget()
    mothers = (FolderAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "folder information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of folder information error",
        "classDescription": "class contained all basic information/functinality of a folder information error"
    }
