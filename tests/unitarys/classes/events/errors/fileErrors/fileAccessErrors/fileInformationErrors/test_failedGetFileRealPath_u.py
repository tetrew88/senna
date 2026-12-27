"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFileRealPath
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "failed get file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get file real path error"
    }
