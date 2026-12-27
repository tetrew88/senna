"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileNotConform
    target = BytesFileTarget()
    mothers = (FileNotConform, BytesFileError)
    defaultValues = {
        "eventType": "bytesFileError",
        "event": "bytes file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of bytes file not conform error",
        "classDescription": "class contained all basic information/functinality of a bytes file not conform error"
    }
