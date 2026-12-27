"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFilePriorityError
    target = BytesFileTarget()
    mothers = (FilePriorityError, BytesFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "bytesFileStateError",
        "event": "bytes file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bytes file priority error",
        "classDescription": "class contained all basic information/functinality of a bytes file priority error"
    }
