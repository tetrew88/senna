"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileOperationError
    target = FileTarget()
    mothers = (FileOperationEvent, FileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "fileOperationError",
        "event": "file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file operation error",
        "classDescription": "class contained all basic information/functinality of all file operation error of the core"
    }
