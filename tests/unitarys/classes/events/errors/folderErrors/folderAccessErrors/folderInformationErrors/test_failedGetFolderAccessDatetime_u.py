"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFolderAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFolderAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFolderAccessDatetime
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "failed get folder access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get folder access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get folder access datetime error"
    }
