"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderDeleted
    target = FolderTarget()
