"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderConformityChecked
    target = FolderTarget()
