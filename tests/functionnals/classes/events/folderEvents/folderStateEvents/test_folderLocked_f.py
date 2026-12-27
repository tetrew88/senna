"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderLocked
    target = FolderTarget()
