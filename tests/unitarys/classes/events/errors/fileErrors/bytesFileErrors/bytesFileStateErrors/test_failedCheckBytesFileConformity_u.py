"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedCheckBytesFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesFileConformity
    target = BytesFileTarget()
    mothers = (FailedCheckFileConformity, BytesFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesFileStateError",
        "event": "failed check bytes file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes file conformity error"
    }
