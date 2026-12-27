"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedInspectJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectJsonFile
    target = JsonFileTarget()
    mothers = (FailedInspectFile, JsonFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "jsonFileAccessError",
        "event": "failed inspect json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect json file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect json file error"
    }
