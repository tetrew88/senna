"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderUnlocked
    target = FolderTarget()
