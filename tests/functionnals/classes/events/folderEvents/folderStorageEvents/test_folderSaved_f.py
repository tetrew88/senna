"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderSaved
    target = FolderTarget()
