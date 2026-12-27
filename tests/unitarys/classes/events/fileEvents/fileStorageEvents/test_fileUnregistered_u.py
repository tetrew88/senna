"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileUnregistered
    target = FileTarget()
    mothers = (FileStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "fileStorageEvent",
        "event": "file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file unregistered event",
        "classDescription": "class contained all basic information/functinality of a file unregistered event"
    }
