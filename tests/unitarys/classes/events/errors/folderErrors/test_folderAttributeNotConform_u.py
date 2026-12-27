"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderAttributeNotConform
    target = FolderTarget()
    mothers = (ClassAttributeNotConform, FolderError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "folderError",
        "event": "folder attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of folder attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a folder attribute not conform error"
    }
