"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.bytesFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileTagsError
    target = BytesFileTarget()
    mothers = (FileTagsError, BytesFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "bytesFileTagsError",
        "event": "bytes file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes file tags error",
        "classDescription": "class contained all basic information/functinality of all bytes file tags error of the core"
    }
