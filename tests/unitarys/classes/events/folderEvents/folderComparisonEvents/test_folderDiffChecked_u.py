"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_folderDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the FolderDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = FolderDiffChecked
    target = FolderTarget()
    mothers = (FolderComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "folderComparisonEvent",
        "event": "folder diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder diff checked event",
        "classDescription": "class contained all basic information/functinality of a folder diff checked event"
    }
