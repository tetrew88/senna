"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_folderComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FolderComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FolderComparisonEvent
    target = FolderTarget()
    mothers = (ClassComparisonEvent, FolderEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "folderComparisonEvent",
        "event": "folder comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder comparison event",
        "classDescription": "class contained all basic information/functinality of a folder comparison event"
    }
