"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFilePath
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "failed get file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get file path error",
        "classDescription": "class contained all basic information/functinality of a failed get file path error"
    }
