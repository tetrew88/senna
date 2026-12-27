"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedActivateFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateFile
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "fileStateError",
        "event": "failed activate file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate file error",
        "classDescription": "class contained all basic information/functinality of a failed activate file error"
    }
