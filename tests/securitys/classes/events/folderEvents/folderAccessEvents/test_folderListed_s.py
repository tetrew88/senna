"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderListed import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderListed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderListed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderListed
    target = FolderTarget()
