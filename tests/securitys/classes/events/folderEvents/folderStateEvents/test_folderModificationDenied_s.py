"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderModificationDenied
    target = FolderTarget()
