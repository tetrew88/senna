"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedInspectFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectFolder
    target = FolderTarget()
    mothers = (FolderAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "folderAccessError",
        "event": "failed inspect folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect folder error",
        "classDescription": "class contained all basic information/functinality of a failed inspect folder error"
    }
