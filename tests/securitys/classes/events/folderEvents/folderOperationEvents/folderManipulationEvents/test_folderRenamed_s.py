"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderRenamed
    target = FolderTarget()
