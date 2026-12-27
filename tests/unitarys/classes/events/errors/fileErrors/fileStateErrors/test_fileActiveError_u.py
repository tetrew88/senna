"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileActiveError
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "fileStateError",
        "event": "file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of file active error",
        "classDescription": "class contained all basic information/functinality of a file active error"
    }
