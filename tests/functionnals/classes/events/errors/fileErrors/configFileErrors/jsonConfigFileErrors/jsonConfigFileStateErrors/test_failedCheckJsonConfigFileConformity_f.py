"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedCheckJsonConfigFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonConfigFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonConfigFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonConfigFileConformity
    target = JsonConfigFileTarget()
