"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedCheckJsonFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonFileConformity
    target = JsonFileTarget()
