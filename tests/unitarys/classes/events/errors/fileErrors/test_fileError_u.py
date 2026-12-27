"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileError
    target = FileTarget()
    mothers = (FileEvent, ClassError)
    defaultValues = {
        "eventType": "fileError",
        "event": "file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file error",
        "classDescription": "class contained all basic information/functinality of all file error of the core"
    }
