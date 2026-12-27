"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileNotConform
    target = FileTarget()
    mothers = (ClassNotConform, FileError)
    defaultValues = {
        "eventType": "fileError",
        "event": "file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of file not conform error",
        "classDescription": "class contained all basic information/functinality of a file not conform error"
    }
