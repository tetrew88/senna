"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.failedRemoveJsonFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveJsonFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveJsonFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveJsonFileTag
    target = JsonFileTarget()
