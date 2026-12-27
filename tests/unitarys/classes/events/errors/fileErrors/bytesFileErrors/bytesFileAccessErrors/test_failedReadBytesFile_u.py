"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.failedReadBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadBytesFile
    target = BytesFileTarget()
    mothers = (FailedReadFile, BytesFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesFileAccessError",
        "event": "failed read bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed read bytes file error"
    }
