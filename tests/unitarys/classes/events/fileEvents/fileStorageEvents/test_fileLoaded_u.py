"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileLoaded
    target = FileTarget()
    mothers = (FileStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "fileStorageEvent",
        "event": "file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file loaded event",
        "classDescription": "class contained all basic information/functinality of a file loaded event"
    }
