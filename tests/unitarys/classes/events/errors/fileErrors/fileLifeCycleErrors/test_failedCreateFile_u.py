"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedCreateFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateFile
    target = FileTarget()
    mothers = (FileLifeCycleError,)
    defaultValues = {
        "eventType": "fileLifeCycleError",
        "event": "failed create file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create file error",
        "classDescription": "class contained all basic information/functinality of a failed create file error"
    }
