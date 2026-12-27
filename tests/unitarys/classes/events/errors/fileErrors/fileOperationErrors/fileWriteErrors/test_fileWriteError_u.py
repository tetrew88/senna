"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileWriteErrors.fileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileWriteError
    target = FileTarget()
    mothers = (FileWriteEvent, FileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "fileWriteError",
        "event": "file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of file write error",
        "classDescription": "class contained all basic information/functinality of all file write error of the core"
    }
