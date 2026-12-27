"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderTagsErrors.folderTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderTagsError
    target = FolderTarget()
