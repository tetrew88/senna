"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedUpdateFolderTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFolderTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFolderTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFolderTimeToLive
    target = FolderTarget()
    mothers = (FolderLifeCycleError,)
    defaultValues = {
        "eventType": "folderLifeCycleError",
        "event": "failed update folder time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update folder time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update folder time to live error"
    }
