"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedCheckFolderConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFolderConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFolderConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFolderConformity
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "folderStateError",
        "event": "failed check folder conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check folder conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check folder conformity error"
    }
