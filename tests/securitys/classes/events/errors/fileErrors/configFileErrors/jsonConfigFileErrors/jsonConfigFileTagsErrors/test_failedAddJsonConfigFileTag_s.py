"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileTagsErrors.failedAddJsonConfigFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddJsonConfigFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddJsonConfigFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddJsonConfigFileTag
    target = JsonConfigFileTarget()
