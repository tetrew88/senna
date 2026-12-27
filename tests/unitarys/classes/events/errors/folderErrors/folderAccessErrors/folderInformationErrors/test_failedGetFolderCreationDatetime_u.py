"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFolderCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFolderCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFolderCreationDatetime
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "failed get folder creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get folder creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get folder creation datetime error"
    }
