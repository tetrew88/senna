"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileAttributeNotConform
    target = FileTarget()
    mothers = (ClassAttributeNotConform, FileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "fileError",
        "event": "file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a file attribute not conform error"
    }
