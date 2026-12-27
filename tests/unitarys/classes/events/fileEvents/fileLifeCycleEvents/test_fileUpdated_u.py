"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileUpdated
    target = FileTarget()
    mothers = (FileLifeCycleEvent,)
    defaultValues = {
        "eventType": "fileLifeCycleEvent",
        "event": "file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file updated event",
        "classDescription": "class contained all basic information/functinality of a file updated event"
    }
