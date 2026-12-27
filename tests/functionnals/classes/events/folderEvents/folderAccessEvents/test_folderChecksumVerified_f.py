"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderChecksumVerified
    target = FolderTarget()
