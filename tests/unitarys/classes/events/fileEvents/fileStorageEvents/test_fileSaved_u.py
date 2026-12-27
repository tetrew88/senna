"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileSaved
    target = FileTarget()
    mothers = (FileStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "fileStorageEvent",
        "event": "file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file saved event",
        "classDescription": "class contained all basic information/functinality of a file saved event"
    }
