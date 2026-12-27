"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonFileSymlink
    target = JsonFileTarget()
    mothers = (FailedCheckFileSymlink, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonFileInformationError",
        "event": "failed check json file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check json file symlink error"
    }
