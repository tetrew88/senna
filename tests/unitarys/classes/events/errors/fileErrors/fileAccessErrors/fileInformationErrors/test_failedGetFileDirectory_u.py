"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFileDirectory
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "failed get file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get file directory error"
    }
