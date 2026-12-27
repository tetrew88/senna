"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedInitializeBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeBytesFile
    target = BytesFileTarget()
    mothers = (FailedInitializeFile, BytesFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesFileLifeCycleError",
        "event": "failed initialize bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize bytes file error"
    }
