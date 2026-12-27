"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderManipulationEvent
    target = FolderTarget()
