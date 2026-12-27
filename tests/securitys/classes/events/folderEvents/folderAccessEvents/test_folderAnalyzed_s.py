"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderAnalyzed import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderAnalyzed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderAnalyzed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderAnalyzed
    target = FolderTarget()
