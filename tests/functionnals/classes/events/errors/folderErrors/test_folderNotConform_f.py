"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderNotConform
    target = FolderTarget()
