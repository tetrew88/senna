"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderNotConform
    target = FolderTarget()
    mothers = (ClassNotConform, FolderError)
    defaultValues = {
        "eventType": "folderError",
        "event": "folder not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of folder not conform error",
        "classDescription": "class contained all basic information/functinality of a folder not conform error"
    }
