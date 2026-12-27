"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedCheckFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFileConformity
    target = FileTarget()
