"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.invalidJsonFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidJsonFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidJsonFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidJsonFileChecksum
    target = JsonFileTarget()
