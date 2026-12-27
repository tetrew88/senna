"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderUnlockedError
    target = FolderTarget()
