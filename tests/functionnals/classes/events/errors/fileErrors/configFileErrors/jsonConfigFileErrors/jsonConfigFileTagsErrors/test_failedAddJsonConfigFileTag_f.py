"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileTagsErrors.failedAddJsonConfigFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddJsonConfigFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddJsonConfigFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddJsonConfigFileTag
    target = JsonConfigFileTarget()
