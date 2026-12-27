"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.encryptedFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileExpiredError
    target = EncryptedFileTarget()
    mothers = (FileExpiredError, EncryptedFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleError",
        "event": "encrypted file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of encrypted file expired error",
        "classDescription": "class contained all basic information/functinality of an encrypted file expired error"
    }
