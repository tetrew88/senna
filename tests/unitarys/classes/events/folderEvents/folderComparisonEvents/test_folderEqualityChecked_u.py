"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_folderEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the FolderEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = FolderEqualityChecked
    target = FolderTarget()
    mothers = (FolderComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "folderComparisonEvent",
        "event": "folder equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder equality checked event",
        "classDescription": "class contained all basic information/functinality of a folder equality checked event"
    }
