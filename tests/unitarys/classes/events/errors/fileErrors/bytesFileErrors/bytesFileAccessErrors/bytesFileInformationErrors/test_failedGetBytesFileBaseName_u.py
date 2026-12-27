"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFileBaseName
    target = BytesFileTarget()
    mothers = (FailedGetFileBaseName, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file base name error"
    }
