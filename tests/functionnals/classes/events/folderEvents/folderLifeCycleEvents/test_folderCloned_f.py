"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderCloned
    target = FolderTarget()
