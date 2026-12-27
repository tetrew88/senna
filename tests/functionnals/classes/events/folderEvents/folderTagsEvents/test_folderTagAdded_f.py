"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderTagAdded
    target = FolderTarget()
