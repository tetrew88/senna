"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileUnlockedError
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "fileStateError",
        "event": "file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of file unlocked error",
        "classDescription": "class contained all basic information/functinality of a file unlocked error"
    }
