"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderSerializationEvent
    target = FolderTarget()
