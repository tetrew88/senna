"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFileCreationDatetime
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "failed get file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get file creation datetime error"
    }
