"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderAccessDenied
    target = FolderTarget()
