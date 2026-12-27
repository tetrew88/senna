"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFileAccessDatetime
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "failed get file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get file access datetime error"
    }
