"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileAlreadyExists
    target = FileTarget()
    mothers = (FileOperationError,)
    defaultValues = {
        "fileAction": "",
        "eventType": "fileOperationError",
        "event": "file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of file already exists error",
        "classDescription": "class contained all basic information/functinality of a file already exists error"
    }
