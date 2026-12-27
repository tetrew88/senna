"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.fileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileTagsError
    target = FileTarget()
    mothers = (ClassTagsError, FileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "fileTagsError",
        "event": "file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of file tags error",
        "classDescription": "class contained all basic information/functinality of all file tags error of the core"
    }
