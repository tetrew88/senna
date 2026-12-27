"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderExtraDataUpdated
    target = FolderTarget()
