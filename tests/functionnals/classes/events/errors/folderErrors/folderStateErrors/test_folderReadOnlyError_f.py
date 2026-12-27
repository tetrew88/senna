"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderReadOnlyError
    target = FolderTarget()
