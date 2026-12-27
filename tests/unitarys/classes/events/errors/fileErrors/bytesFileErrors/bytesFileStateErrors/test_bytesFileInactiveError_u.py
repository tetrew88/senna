"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileInactiveError
    target = BytesFileTarget()
    mothers = (FileInactiveError, BytesFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesFileStateError",
        "event": "bytes file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes file inactive error",
        "classDescription": "class contained all basic information/functinality of a bytes file inactive error"
    }
