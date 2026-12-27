"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.invalidFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidFileChecksum
    target = FileTarget()
