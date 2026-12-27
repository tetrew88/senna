"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedAnalyzeFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAnalyzeFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAnalyzeFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAnalyzeFolder
    target = FolderTarget()
    mothers = (FolderAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "folderAccessError",
        "event": "failed analyze folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed analyze folder error",
        "classDescription": "class contained all basic information/functinality of a failed analyze folder error"
    }
