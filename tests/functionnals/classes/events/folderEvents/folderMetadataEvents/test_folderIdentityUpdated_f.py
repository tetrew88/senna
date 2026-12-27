"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderIdentityUpdated
    target = FolderTarget()
