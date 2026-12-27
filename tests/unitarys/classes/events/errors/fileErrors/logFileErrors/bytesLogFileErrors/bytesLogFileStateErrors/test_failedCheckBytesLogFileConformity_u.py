"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedCheckBytesLogFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesLogFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesLogFileConformity
    target = BytesLogFileTarget()
    mothers = (FailedCheckBytesFileConformity, FailedCheckLogFileConformity, BytesLogFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesLogFileStateError",
        "event": "failed check bytes log file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes log file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes log file conformity error"
    }
