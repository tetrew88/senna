"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderPriorityChanged
    target = FolderTarget()
