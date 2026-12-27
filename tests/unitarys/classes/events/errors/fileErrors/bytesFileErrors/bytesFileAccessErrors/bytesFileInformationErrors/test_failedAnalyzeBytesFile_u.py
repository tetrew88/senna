"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedAnalyzeBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAnalyzeBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAnalyzeBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAnalyzeBytesFile
    target = BytesFileTarget()
    mothers = (BytesFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "bytesFileInformationError",
        "event": "failed analyze bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed analyze bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed analyze bytes file error"
    }
