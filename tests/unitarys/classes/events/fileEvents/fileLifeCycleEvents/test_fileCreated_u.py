"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileCreated
    target = FileTarget()
    mothers = (FileLifeCycleEvent,)
    defaultValues = {
        "eventType": "fileLifeCycleEvent",
        "event": "file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file created event",
        "classDescription": "class contained all basic information/functinality of a file created event"
    }
