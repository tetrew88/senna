"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedCreateBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateBytesFile
    target = BytesFileTarget()
    mothers = (FailedCreateFile, BytesFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesFileLifeCycleError",
        "event": "failed create bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed create bytes file error"
    }
