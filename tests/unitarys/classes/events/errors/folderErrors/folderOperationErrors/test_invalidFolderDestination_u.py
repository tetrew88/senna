"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.invalidFolderDestination import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidFolderDestination_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidFolderDestination

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidFolderDestination
    target = FolderTarget()
    mothers = (FolderOperationError,)
    defaultValues = {
        "folderAction": "",
        "eventType": "folderOperationError",
        "event": "invalid folder destination",
        "eventCode": 400,
        "eventLevel": 2,
        "description": "instance of invalid folder destination error",
        "classDescription": "class contained all basic information/functinality of an invalid folder destination error"
    }
