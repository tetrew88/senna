"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderStateError
    target = FolderTarget()
