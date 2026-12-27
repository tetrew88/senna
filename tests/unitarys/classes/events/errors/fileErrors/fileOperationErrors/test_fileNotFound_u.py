"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileNotFound
    target = FileTarget()
    mothers = (FileOperationError,)
    defaultValues = {
        "fileAction": "",
        "eventType": "fileOperationError",
        "event": "file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of file not found error",
        "classDescription": "class contained all basic information/functinality of a file not found error"
    }
