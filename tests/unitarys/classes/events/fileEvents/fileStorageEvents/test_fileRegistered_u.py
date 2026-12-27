"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileRegistered
    target = FileTarget()
    mothers = (FileStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "fileStorageEvent",
        "event": "file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file registered event",
        "classDescription": "class contained all basic information/functinality of a file registered event"
    }
