"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderTagsUpdated
    target = FolderTarget()
