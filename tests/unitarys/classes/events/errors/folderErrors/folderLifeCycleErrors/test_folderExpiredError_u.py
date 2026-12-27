"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.folderExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderExpiredError
    target = FolderTarget()
    mothers = (FolderLifeCycleError,)
    defaultValues = {
        "eventType": "folderLifeCycleError",
        "event": "folder expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of folder expired error",
        "classDescription": "class contained all basic information/functinality of a folder expired error"
    }
