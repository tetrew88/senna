"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.invalidJsonFileRootType import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidJsonFileRootType_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidJsonFileRootType

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidJsonFileRootType
    target = JsonFileTarget()
