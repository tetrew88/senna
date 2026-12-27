"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedCheckJsonConfigFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonConfigFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonConfigFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonConfigFileConformity
    target = JsonConfigFileTarget()
