"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.folderLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderLifeCycleError
    target = FolderTarget()
    mothers = (ClassLifeCycleError, FolderError)
    defaultValues = {
        "eventType": "folderLifeCycleError",
        "event": "folder life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of folder life cycle error",
        "classDescription": "class contained all basic information/functinality of all folder life cycle error of the core"
    }
