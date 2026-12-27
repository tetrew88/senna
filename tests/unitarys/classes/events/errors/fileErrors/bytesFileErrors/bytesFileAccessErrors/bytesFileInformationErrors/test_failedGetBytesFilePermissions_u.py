"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFilePermissions
    target = BytesFileTarget()
    mothers = (FailedGetFilePermissions, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file permissions error"
    }
