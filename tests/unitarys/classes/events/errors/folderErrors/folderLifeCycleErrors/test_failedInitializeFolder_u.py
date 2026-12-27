"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedInitializeFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeFolder
    target = FolderTarget()
    mothers = (FolderLifeCycleError,)
    defaultValues = {
        "eventType": "folderLifeCycleError",
        "event": "failed initialize folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize folder error",
        "classDescription": "class contained all basic information/functinality of a failed initialize folder error"
    }
