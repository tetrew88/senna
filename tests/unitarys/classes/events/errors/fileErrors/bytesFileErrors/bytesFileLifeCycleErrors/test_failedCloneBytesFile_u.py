"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedCloneBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneBytesFile
    target = BytesFileTarget()
    mothers = (FailedCloneFile, BytesFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesFileLifeCycleError",
        "event": "failed clone bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed clone bytes file error"
    }
