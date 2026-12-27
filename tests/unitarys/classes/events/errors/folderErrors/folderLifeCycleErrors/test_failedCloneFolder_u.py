"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedCloneFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneFolder
    target = FolderTarget()
    mothers = (FolderLifeCycleError,)
    defaultValues = {
        "eventType": "folderLifeCycleError",
        "event": "failed clone folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone folder error",
        "classDescription": "class contained all basic information/functinality of a failed clone folder error"
    }
