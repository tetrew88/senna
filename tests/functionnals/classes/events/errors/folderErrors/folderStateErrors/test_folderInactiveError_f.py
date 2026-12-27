"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderInactiveError
    target = FolderTarget()
