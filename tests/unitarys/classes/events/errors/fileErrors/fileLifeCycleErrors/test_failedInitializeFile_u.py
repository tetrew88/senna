"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedInitializeFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeFile
    target = FileTarget()
    mothers = (FileLifeCycleError,)
    defaultValues = {
        "eventType": "fileLifeCycleError",
        "event": "failed initialize file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize file error"
    }
