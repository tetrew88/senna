"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedCreateFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateFolder
    target = FolderTarget()
    mothers = (FolderLifeCycleError,)
    defaultValues = {
        "eventType": "folderLifeCycleError",
        "event": "failed create folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create folder error",
        "classDescription": "class contained all basic information/functinality of a failed create folder error"
    }
