"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.encryptedFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileLifeCycleError
    target = EncryptedFileTarget()
    mothers = (FileLifeCycleError, EncryptedFileError)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleError",
        "event": "encrypted file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted file life cycle error",
        "classDescription": "class contained all basic information/functinality of all encrypted file life cycle error of the core"
    }
