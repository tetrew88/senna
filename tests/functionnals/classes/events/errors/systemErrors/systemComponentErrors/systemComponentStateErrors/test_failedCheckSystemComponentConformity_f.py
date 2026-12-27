"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedCheckSystemComponentConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemComponentConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemComponentConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemComponentConformity
    target = SystemComponentTarget()
