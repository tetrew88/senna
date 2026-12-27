"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedCloneBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedCloneBytesFile, FailedCloneLogFile, BytesLogFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleError",
        "event": "failed clone bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed clone bytes log file error"
    }
