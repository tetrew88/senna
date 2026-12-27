"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderManipulationEvent
    target = FolderTarget()
