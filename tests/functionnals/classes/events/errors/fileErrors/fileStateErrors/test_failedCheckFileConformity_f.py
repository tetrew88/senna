"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedCheckFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckFileConformity
    target = FileTarget()
