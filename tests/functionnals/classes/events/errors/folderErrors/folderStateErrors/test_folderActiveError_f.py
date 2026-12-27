"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderActiveError
    target = FolderTarget()
