"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.invalidJsonConfigFileRootType import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidJsonConfigFileRootType_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidJsonConfigFileRootType

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidJsonConfigFileRootType
    target = JsonConfigFileTarget()
