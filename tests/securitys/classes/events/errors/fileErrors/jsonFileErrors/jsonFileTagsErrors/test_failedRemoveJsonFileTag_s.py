"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.failedRemoveJsonFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveJsonFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveJsonFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveJsonFileTag
    target = JsonFileTarget()
