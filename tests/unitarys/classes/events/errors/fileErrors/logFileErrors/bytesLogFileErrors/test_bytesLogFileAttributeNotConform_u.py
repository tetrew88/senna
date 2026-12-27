"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileAttributeNotConform
    target = BytesLogFileTarget()
    mothers = (BytesFileAttributeNotConform, LogFileAttributeNotConform, BytesLogFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "bytesLogFileError",
        "event": "bytes log file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of bytes log file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a bytes log file attribute not conform error"
    }
