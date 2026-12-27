"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileLockedError
    target = BytesFileTarget()
    mothers = (FileLockedError, BytesFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesFileStateError",
        "event": "bytes file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of bytes file locked error",
        "classDescription": "class contained all basic information/functinality of a bytes file locked error"
    }
