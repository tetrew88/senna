"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileWriteErrors.failedAppendFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendFile
    target = FileTarget()
    mothers = (FileWriteError,)
    defaultValues = {
        "fileAction": "append",
        "eventType": "fileWriteError",
        "event": "failed append file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append file error",
        "classDescription": "class contained all basic information/functinality of a failed append file error"
    }
