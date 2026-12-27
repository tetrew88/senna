"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileNotConform
    target = BytesLogFileTarget()
    mothers = (BytesFileNotConform, LogFileNotConform, BytesLogFileError)
    defaultValues = {
        "eventType": "bytesLogFileError",
        "event": "bytes log file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of bytes log file not conform error",
        "classDescription": "class contained all basic information/functinality of a bytes log file not conform error"
    }
