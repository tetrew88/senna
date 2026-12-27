"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderTagRemoved
    target = FolderTarget()
