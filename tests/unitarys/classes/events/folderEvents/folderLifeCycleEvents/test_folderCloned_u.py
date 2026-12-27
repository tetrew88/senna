"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderCloned import *
from tests.commons.commonOperationTests_u import *

class Test_folderCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the FolderCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = FolderCloned
    target = FolderTarget()
    mothers = (FolderLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "folderLifeCycleEvent",
        "event": "folder cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder cloned event",
        "classDescription": "class contained all basic information/functinality of a folder cloned event"
    }
