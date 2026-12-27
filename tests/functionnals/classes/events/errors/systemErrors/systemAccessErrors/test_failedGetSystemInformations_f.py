"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedGetSystemInformations import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetSystemInformations_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetSystemInformations

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedGetSystemInformations
    target = SystemTarget()
