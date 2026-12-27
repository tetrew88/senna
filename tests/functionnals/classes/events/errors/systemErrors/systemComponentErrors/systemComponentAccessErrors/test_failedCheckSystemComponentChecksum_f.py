"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedCheckSystemComponentChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemComponentChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemComponentChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemComponentChecksum
    target = SystemComponentTarget()
