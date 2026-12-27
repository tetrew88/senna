"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFileSize
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "failed get file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get file size error",
        "classDescription": "class contained all basic information/functinality of a failed get file size error"
    }
