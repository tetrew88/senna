"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileActiveError
    target = BytesFileTarget()
    mothers = (FileActiveError, BytesFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesFileStateError",
        "event": "bytes file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes file active error",
        "classDescription": "class contained all basic information/functinality of a bytes file active error"
    }
