"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderStateChanged
    target = FolderTarget()
