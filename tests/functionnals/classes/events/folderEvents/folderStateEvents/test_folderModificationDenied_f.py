"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderModificationDenied
    target = FolderTarget()
