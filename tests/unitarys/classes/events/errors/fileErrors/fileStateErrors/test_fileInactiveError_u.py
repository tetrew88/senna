"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileInactiveError
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "fileStateError",
        "event": "file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of file inactive error",
        "classDescription": "class contained all basic information/functinality of a file inactive error"
    }
