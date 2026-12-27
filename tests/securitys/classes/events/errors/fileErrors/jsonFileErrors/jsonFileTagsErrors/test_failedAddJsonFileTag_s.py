"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.failedAddJsonFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddJsonFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddJsonFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddJsonFileTag
    target = JsonFileTarget()
