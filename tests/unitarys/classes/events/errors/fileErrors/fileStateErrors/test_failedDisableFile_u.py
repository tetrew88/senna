"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedDisableFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableFile
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "fileStateError",
        "event": "failed disable file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable file error",
        "classDescription": "class contained all basic information/functinality of a failed disable file error"
    }
