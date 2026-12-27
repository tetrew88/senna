"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderError
    target = FolderTarget()
    mothers = (FolderEvent, ClassError)
    defaultValues = {
        "eventType": "folderError",
        "event": "folder error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder error",
        "classDescription": "class contained all basic information/functinality of all folder error of the core"
    }
