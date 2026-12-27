"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderLockedError
    target = FolderTarget()
