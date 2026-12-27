"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileAttributeNotConform
    target = BytesFileTarget()
    mothers = (FileAttributeNotConform, BytesFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "bytesFileError",
        "event": "bytes file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of bytes file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a bytes file attribute not conform error"
    }
