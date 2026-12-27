"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderPriorityChanged
    target = FolderTarget()
