"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedResetFolderTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetFolderTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetFolderTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetFolderTimeToLive
    target = FolderTarget()
    mothers = (FolderLifeCycleError,)
    defaultValues = {
        "eventType": "folderLifeCycleError",
        "event": "failed reset folder time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset folder time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset folder time to live error"
    }
