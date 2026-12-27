"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedCheckEncryptedFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedFileConformity
    target = EncryptedFileTarget()
    mothers = (FailedCheckFileConformity, EncryptedFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedFileStateError",
        "event": "failed check encrypted file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted file conformity error"
    }
