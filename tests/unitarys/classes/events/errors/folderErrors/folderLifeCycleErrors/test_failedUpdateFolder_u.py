"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedUpdateFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFolder
    target = FolderTarget()
    mothers = (FolderLifeCycleError,)
    defaultValues = {
        "eventType": "folderLifeCycleError",
        "event": "failed update folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update folder error",
        "classDescription": "class contained all basic information/functinality of a failed update folder error"
    }
