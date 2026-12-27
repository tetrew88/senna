"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileSerializationErrors.encryptedFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileSerializationError
    target = EncryptedFileTarget()
    mothers = (FileSerializationError, EncryptedFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedFileSerializationError",
        "event": "encrypted file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted file serialization error",
        "classDescription": "class contained all basic information/functinality of all encrypted file serialization error of the core"
    }
