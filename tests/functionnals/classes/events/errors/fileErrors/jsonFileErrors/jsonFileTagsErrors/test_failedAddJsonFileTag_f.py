"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.failedAddJsonFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddJsonFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddJsonFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddJsonFileTag
    target = JsonFileTarget()
