"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileTagsErrors.failedRemoveJsonConfigFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveJsonConfigFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveJsonConfigFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveJsonConfigFileTag
    target = JsonConfigFileTarget()
