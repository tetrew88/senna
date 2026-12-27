"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.failedInspectFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectFile
    target = FileTarget()
    mothers = (FileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "fileAccessError",
        "event": "failed inspect file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect file error"
    }
