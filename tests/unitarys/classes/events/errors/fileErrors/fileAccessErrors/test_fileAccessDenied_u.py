"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileAccessDenied
    target = FileTarget()
    mothers = (FileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "fileAccessError",
        "event": "file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of file access denied error",
        "classDescription": "class contained all basic information/functinality of a file access denied error"
    }
