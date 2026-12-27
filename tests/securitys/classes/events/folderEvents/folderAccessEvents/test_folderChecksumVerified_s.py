"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderChecksumVerified
    target = FolderTarget()
