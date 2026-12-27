"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFileExtension
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "failed get file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get file extension error"
    }
