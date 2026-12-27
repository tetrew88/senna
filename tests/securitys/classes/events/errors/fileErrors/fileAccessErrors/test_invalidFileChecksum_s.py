"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.invalidFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidFileChecksum
    target = FileTarget()
