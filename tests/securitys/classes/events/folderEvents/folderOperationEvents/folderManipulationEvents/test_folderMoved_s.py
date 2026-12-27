"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderMoved
    target = FolderTarget()
