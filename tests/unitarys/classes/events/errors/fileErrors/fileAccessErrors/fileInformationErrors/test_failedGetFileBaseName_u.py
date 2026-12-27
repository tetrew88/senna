"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFileBaseName
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "failed get file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get file base name error"
    }
