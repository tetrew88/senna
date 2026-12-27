"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFilePermissions
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "failed get file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get file permissions error"
    }
