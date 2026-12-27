"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.fileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileInformationError
    target = FileTarget()
    mothers = (FileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of file information error",
        "classDescription": "class contained all basic information/functinality of a file information error"
    }
