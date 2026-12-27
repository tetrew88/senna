"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedCheckEncryptedLogFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedLogFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedLogFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedLogFileConformity
    target = EncryptedLogFileTarget()
    mothers = (FailedCheckEncryptedFileConformity, FailedCheckLogFileConformity, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedLogFileStateError",
        "event": "failed check encrypted log file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted log file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted log file conformity error"
    }
