"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderPriorityError
    target = FolderTarget()
