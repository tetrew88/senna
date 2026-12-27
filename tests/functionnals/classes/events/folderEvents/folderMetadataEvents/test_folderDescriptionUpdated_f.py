"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderDescriptionUpdated
    target = FolderTarget()
