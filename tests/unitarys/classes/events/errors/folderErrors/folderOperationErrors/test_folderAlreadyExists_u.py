"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderAlreadyExists
    target = FolderTarget()
    mothers = (FolderOperationError,)
    defaultValues = {
        "folderAction": "",
        "eventType": "folderOperationError",
        "event": "folder already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of folder already exists error",
        "classDescription": "class contained all basic information/functinality of a folder already exists error"
    }
