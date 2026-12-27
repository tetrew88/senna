"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileWriteErrors.failedWriteFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteFile
    target = FileTarget()
    mothers = (FileWriteError,)
    defaultValues = {
        "fileAction": "write",
        "eventType": "fileWriteError",
        "event": "failed write file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write file error",
        "classDescription": "class contained all basic information/functinality of a failed write file error"
    }
