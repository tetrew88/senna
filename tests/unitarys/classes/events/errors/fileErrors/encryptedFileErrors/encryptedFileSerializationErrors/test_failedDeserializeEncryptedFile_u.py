"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileSerializationErrors.failedDeserializeEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedDeserializeFile, EncryptedFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedFileSerializationError",
        "event": "failed deserialize encrypted file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize encrypted file error"
    }
