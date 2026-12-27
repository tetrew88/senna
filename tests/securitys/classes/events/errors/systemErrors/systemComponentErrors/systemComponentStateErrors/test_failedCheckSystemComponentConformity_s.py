"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedCheckSystemComponentConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemComponentConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemComponentConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemComponentConformity
    target = SystemComponentTarget()
