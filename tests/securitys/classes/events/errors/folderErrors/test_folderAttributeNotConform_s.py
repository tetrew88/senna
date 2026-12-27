"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderAttributeNotConform
    target = FolderTarget()
