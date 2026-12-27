"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileUnlockedError
    target = BytesFileTarget()
    mothers = (FileUnlockedError, BytesFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesFileStateError",
        "event": "bytes file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes file unlocked error",
        "classDescription": "class contained all basic information/functinality of a bytes file unlocked error"
    }
