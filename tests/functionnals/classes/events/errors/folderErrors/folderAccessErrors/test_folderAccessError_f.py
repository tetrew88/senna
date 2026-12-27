"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderAccessError
    target = FolderTarget()
