"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.failedReadFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadFile
    target = FileTarget()
    mothers = (FileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "fileAccessError",
        "event": "failed read file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read file error",
        "classDescription": "class contained all basic information/functinality of a failed read file error"
    }
