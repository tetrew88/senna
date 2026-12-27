"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.invalidJsonFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidJsonFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidJsonFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidJsonFileChecksum
    target = JsonFileTarget()
