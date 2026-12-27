"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.filePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_filePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FilePriorityError
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "fileStateError",
        "event": "file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of file priority error",
        "classDescription": "class contained all basic information/functinality of a file priority error"
    }
