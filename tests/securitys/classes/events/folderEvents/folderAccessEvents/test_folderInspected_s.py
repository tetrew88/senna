"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderInspected
    target = FolderTarget()
