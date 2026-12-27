"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFileName
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "failed get file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get file name error",
        "classDescription": "class contained all basic information/functinality of a failed get file name error"
    }
