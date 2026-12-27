"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileReadOnlyError
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "fileStateError",
        "event": "file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of file read only error",
        "classDescription": "class contained all basic information/functinality of a file read only error"
    }
