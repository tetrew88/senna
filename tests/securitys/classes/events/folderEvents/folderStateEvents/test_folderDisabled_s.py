"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderDisabled
    target = FolderTarget()
