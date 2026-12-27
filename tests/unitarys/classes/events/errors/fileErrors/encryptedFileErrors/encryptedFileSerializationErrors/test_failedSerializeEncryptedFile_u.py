"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileSerializationErrors.failedSerializeEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedSerializeFile, EncryptedFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedFileSerializationError",
        "event": "failed serialize encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize encrypted file error"
    }
