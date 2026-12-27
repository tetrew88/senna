"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedUpdateBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesFile
    target = BytesFileTarget()
    mothers = (FailedUpdateFile, BytesFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesFileLifeCycleError",
        "event": "failed update bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes file error"
    }
