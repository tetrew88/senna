"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedUpdateFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFile
    target = FileTarget()
    mothers = (FileLifeCycleError,)
    defaultValues = {
        "eventType": "fileLifeCycleError",
        "event": "failed update file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update file error",
        "classDescription": "class contained all basic information/functinality of a failed update file error"
    }
