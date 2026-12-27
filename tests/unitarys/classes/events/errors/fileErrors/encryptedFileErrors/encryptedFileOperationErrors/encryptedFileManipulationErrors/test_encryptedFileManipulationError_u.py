"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileManipulationErrors.encryptedFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileManipulationError
    target = EncryptedFileTarget()
    mothers = (FileManipulationError, EncryptedFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "encryptedFileManipulationError",
        "event": "encrypted file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted file manipulation error",
        "classDescription": "class contained all basic information/functinality of all encrypted file manipulation error of the core"
    }
