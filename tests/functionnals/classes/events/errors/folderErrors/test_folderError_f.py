"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderError
    target = FolderTarget()
