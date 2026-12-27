"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFolderModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFolderModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFolderModificationDatetime
    target = FolderTarget()
    mothers = (FolderInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "folderInformationError",
        "event": "failed get folder modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get folder modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get folder modification datetime error"
    }
