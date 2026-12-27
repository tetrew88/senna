"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderCopied
    target = FolderTarget()
