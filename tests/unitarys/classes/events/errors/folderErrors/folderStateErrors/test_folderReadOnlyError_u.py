"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderReadOnlyError
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "folderStateError",
        "event": "folder read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of folder read only error",
        "classDescription": "class contained all basic information/functinality of a folder read only error"
    }
