"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileLockedError
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "fileStateError",
        "event": "file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of file locked error",
        "classDescription": "class contained all basic information/functinality of a file locked error"
    }
