"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderAttributeNotConform
    target = FolderTarget()
