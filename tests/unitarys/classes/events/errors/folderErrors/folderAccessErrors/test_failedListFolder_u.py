"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedListFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedListFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedListFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedListFolder
    target = FolderTarget()
    mothers = (FolderAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "list",
        "eventType": "folderAccessError",
        "event": "failed list folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed list folder error",
        "classDescription": "class contained all basic information/functinality of a failed list folder error"
    }
