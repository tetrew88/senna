"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedCloneFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneFile
    target = FileTarget()
    mothers = (FileLifeCycleError,)
    defaultValues = {
        "eventType": "fileLifeCycleError",
        "event": "failed clone file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone file error",
        "classDescription": "class contained all basic information/functinality of a failed clone file error"
    }
