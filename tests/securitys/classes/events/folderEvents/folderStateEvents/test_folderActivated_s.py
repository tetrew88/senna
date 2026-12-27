"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderActivated
    target = FolderTarget()
