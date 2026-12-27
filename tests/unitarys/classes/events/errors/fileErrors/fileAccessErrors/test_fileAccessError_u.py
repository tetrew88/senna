"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileAccessError
    target = FileTarget()
    mothers = (ClassAccessError, FileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "fileAccessError",
        "event": "file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of file access error",
        "classDescription": "class contained all basic information/functinality of all file access error of the core"
    }
