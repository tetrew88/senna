"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileStateError
    target = FileTarget()
    mothers = (ClassStateError, FileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "fileStateError",
        "event": "file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file state error",
        "classDescription": "class contained all basic information/functinality of all file state error of the core"
    }
